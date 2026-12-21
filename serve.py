#!/usr/bin/env python3
"""Serve the Sort It site, admin API, and 404 page."""
import json
import secrets
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
PORT = 43127
SECRET = ROOT / ".admin-secret"
SESSIONS = set()
ALLOWED_MEDIA = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4", ".webm", ".mov"}


def admin_password():
    if not SECRET.exists():
        SECRET.write_text(secrets.token_urlsafe(9), encoding="utf-8")
    return SECRET.read_text(encoding="utf-8").strip()


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code == 404 and not self.path.startswith("/api/"):
            page = (ROOT / "404.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
            return
        super().send_error(code, message, explain)

    def json_body(self):
        length = int(self.headers.get("Content-Length", "0"))
        return json.loads(self.rfile.read(length) or b"{}")

    def send_json(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def cross_site(self):
        site = self.headers.get("Sec-Fetch-Site")
        return site not in (None, "same-origin", "none")

    def authed(self):
        header = self.headers.get("Authorization", "")
        return header.startswith("Bearer ") and header[7:] in SESSIONS

    def do_GET(self):
        if self.path == "/api/session":
            self.send_json(200, {"mode": "local"})
            return
        if self.path.startswith("/api/"):
            self.send_json(404, {"error": "Not found"})
            return
        super().do_GET()

    def do_POST(self):
        if self.cross_site():
            self.send_json(403, {"error": "Cross-site request refused"})
            return
        if self.path == "/api/login":
            body = self.json_body()
            if body.get("password") != admin_password():
                self.send_json(401, {"error": "Wrong password"})
                return
            token = secrets.token_urlsafe(24)
            SESSIONS.add(token)
            self.send_json(200, {"token": token})
            return
        if self.path == "/api/media":
            if not self.authed():
                self.send_json(401, {"error": "Sign in first"})
                return
            self.save_media()
            return
        self.send_json(404, {"error": "Not found"})

    def do_PUT(self):
        if self.cross_site():
            self.send_json(403, {"error": "Cross-site request refused"})
            return
        if self.path != "/api/content":
            self.send_json(404, {"error": "Not found"})
            return
        if not self.authed():
            self.send_json(401, {"error": "Sign in first"})
            return
        content = self.json_body()
        (ROOT / "content" / "site.json").write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")
        subprocess.run(["python3", "build.py"], cwd=ROOT, check=True)
        self.send_json(200, {"ok": True})

    def save_media(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length > 20_000_000:
            self.send_json(413, {"error": "File is larger than 20 MB"})
            return
        raw = self.rfile.read(length)
        content_type = self.headers.get("Content-Type", "")
        if "multipart/form-data" not in content_type or "boundary=" not in content_type:
            self.send_json(400, {"error": "Expected a file upload"})
            return
        boundary = content_type.split("boundary=", 1)[1].encode()
        parts = raw.split(b"--" + boundary)
        filename = "upload.bin"
        payload = b""
        for part in parts:
            if b"Content-Disposition" not in part:
                continue
            header, _, body = part.partition(b"\r\n\r\n")
            if b'name="file"' not in header:
                continue
            marker = b'filename="'
            start = header.find(marker)
            if start >= 0:
                filename = header[start + len(marker):].split(b'"', 1)[0].decode("utf-8", "ignore")
            payload = body.rsplit(b"\r\n", 1)[0]
        suffix = Path(unquote(filename)).suffix.lower()
        if suffix not in ALLOWED_MEDIA or not payload:
            self.send_json(400, {"error": "Use a photo or video file"})
            return
        safe = "".join(ch if ch.isalnum() or ch in ".-" else "-" for ch in Path(filename).stem)[:40] or "media"
        name = f"{secrets.token_hex(4)}-{safe}{suffix}"
        folder = ROOT / "media"
        folder.mkdir(exist_ok=True)
        (folder / name).write_bytes(payload)
        self.send_json(200, {"path": "media/" + name})


if __name__ == "__main__":
    admin_password()
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Sort It running at http://127.0.0.1:{PORT}")
    server.serve_forever()
