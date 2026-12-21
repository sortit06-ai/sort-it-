const state = { mode: "local", token: "", content: null, dirtyMedia: [] };
const $ = (s) => document.querySelector(s);

function field(label, value, attrs = "") {
  return `<label><span>${label}</span><input value="${escapeAttr(value)}" ${attrs}></label>`;
}
function area(label, value) {
  return `<label><span>${label}</span><textarea>${escapeHtml(value)}</textarea></label>`;
}
function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>]/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[ch]));
}
function escapeAttr(value) {
  return escapeHtml(value).replace(/"/g, "&quot;");
}

async function api(path, options = {}) {
  const headers = Object.assign({}, options.headers || {});
  if (state.token) headers.Authorization = "Bearer " + state.token;
  const response = await fetch(path, Object.assign({}, options, { headers }));
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || "Request failed");
  return data;
}

async function detectMode() {
  try {
    const response = await fetch("api/session", { cache: "no-store" });
    if (response.ok) return "local";
  } catch (error) {}
  return "github";
}

function mediaField(label, path, key) {
  const preview = path ? `<img class="thumb" src="${escapeAttr(path)}" alt="">` : "";
  return `<div class="card" data-media="${key}"><label><span>${label}</span><input value="${escapeAttr(path || "")}" data-path></label><input type="file" accept="image/*,video/*"><p class="note">Upload a photo or video. It is stored with the site.</p>${preview}</div>`;
}

function render() {
  const data = state.content;
  $("[data-panel=studio]").innerHTML = `
    <h2>Studio</h2>
    ${field("Studio name", data.studio.name, 'data-studio="name"')}
    ${field("Tagline", data.studio.tagline, 'data-studio="tagline"')}
    ${field("Email", data.studio.email, 'data-studio="email"')}
    ${field("Phone", data.studio.phone, 'data-studio="phone"')}
    ${field("City", data.studio.city, 'data-studio="city"')}
    ${data.studio.socials.map((social, i) => `<div class="row">${field("Social name", social.label, `data-social="${i}" data-key="label"`)}${field("Social link", social.url, `data-social="${i}" data-key="url"`)}</div>`).join("")}
  `;
  $("[data-panel=home]").innerHTML = `
    <h2>Home</h2>
    ${area("Headline", data.home.headline).replace("<textarea>", '<textarea data-home="headline">')}
    ${field("Kicker", data.home.kicker, 'data-home="kicker"')}
    ${field("Reel line", data.home.reelMeta, 'data-home="reelMeta"')}
    ${area("Intro", data.home.intro).replace("<textarea>", '<textarea data-home="intro">')}
    ${area("Mobile intro", data.home.introMobile).replace("<textarea>", '<textarea data-home="introMobile">')}
    ${field("Showreel button", data.home.showreelLabel, 'data-home="showreelLabel"')}
    ${mediaField("Hero image or video", data.home.heroImage, "home.heroImage")}
    ${mediaField("Showreel file", data.home.showreel, "home.showreel")}
    ${area("Client names, one per line", data.home.clients.join("\n")).replace("<textarea>", '<textarea data-home="clients">')}
  `;
  $("[data-panel=work]").innerHTML = `<h2>Work</h2>` + data.projects.map((project, i) => `
    <div class="card" data-project="${i}">
      <div class="row">${field("Title", project.title, 'data-key="title"')}${field("Year", project.year, 'data-key="year"')}</div>
      ${field("Category line", project.category, 'data-key="category"')}
      <label><span>Filter</span><select data-key="filter">${["commercial","fashion","music","events","weddings","corporate","documentary"].map((item) => `<option ${item === project.filter ? "selected" : ""}>${item}</option>`).join("")}</select></label>
      <label><span>Show on home</span><select data-key="home"><option value="true" ${project.home ? "selected" : ""}>Yes</option><option value="false" ${project.home ? "" : "selected"}>No</option></select></label>
      ${mediaField("Project image", project.image, "project." + i)}
    </div>`).join("") + `<button class="btn light" id="add-project" type="button">Add project</button>`;
  $("[data-panel=services]").innerHTML = `<h2>Services</h2>` + data.services.map((service, i) => `
    <div class="card" data-service="${i}">
      ${field("Title", service.title, 'data-key="title"')}
      ${area("Description", service.description).replace("<textarea>", '<textarea data-key="description">')}
      ${field("Tags, comma separated", service.tags.join(", "), 'data-key="tags"')}
      ${mediaField("Service image", service.image, "service." + i)}
    </div>`).join("");
  $("[data-panel=about]").innerHTML = `
    <h2>About</h2>
    ${area("Headline", data.about.headline).replace("<textarea>", '<textarea data-about="headline">')}
    ${area("Intro", data.about.intro).replace("<textarea>", '<textarea data-about="intro">')}
    ${mediaField("Studio image", data.about.image, "about.image")}
    ${data.about.values.map((value, i) => `<div class="card" data-value="${i}">${field("Value", value.title, 'data-key="title"')}${area("Text", value.text).replace("<textarea>", '<textarea data-key="text">')}</div>`).join("")}
    ${data.about.crew.map((person, i) => `<div class="card" data-crew="${i}">${field("Name", person.name, 'data-key="name"')}${field("Role", person.role, 'data-key="role"')}${mediaField("Portrait", person.image, "crew." + i)}</div>`).join("")}
  `;
  $("[data-panel=publish]").innerHTML = state.mode === "local"
    ? `<h2>Publish</h2><p class="note">Save changes writes them to this preview immediately. To put the site on free GitHub hosting, create a GitHub repository, push this project, and turn on GitHub Pages. After that, this dashboard can publish edits straight to that repository.</p>`
    : `<h2>Publish to GitHub</h2><p class="note">GitHub Pages hosts the site and the uploaded media for free. Use a fine-grained token that can edit contents of the site repository.</p>${field("Repository, owner/name", localStorage.repo || "sortit06-ai/sort-it-", 'id="repo"')}${field("GitHub token", "", 'id="gh-token" type="password"')}<p class="note">The token stays in this browser. It is not saved into the website.</p>`;
  bindUploads();
  $("#add-project")?.addEventListener("click", () => {
    collect();
    state.content.projects.push({ title: "New project", category: "Category — Client", year: "2026", filter: "commercial", home: false, image: "" });
    render();
  });
}

function bindUploads() {
  document.querySelectorAll("[data-media]").forEach((box) => {
    box.querySelector("input[type=file]").addEventListener("change", async (event) => {
      const file = event.target.files[0];
      if (!file) return;
      try {
        const path = await upload(file);
        box.querySelector("[data-path]").value = path;
        setStatus("Uploaded " + file.name, true);
      } catch (error) {
        setStatus(error.message, false);
      }
    });
  });
}

async function upload(file) {
  if (state.mode === "local") {
    const body = new FormData();
    body.append("file", file);
    const data = await api("api/media", { method: "POST", body });
    return data.path;
  }
  const buffer = await file.arrayBuffer();
  const bytes = new Uint8Array(buffer);
  let binary = "";
  bytes.forEach((byte) => { binary += String.fromCharCode(byte); });
  const safe = file.name.toLowerCase().replace(/[^a-z0-9.]+/g, "-");
  const path = "media/" + Date.now() + "-" + safe;
  state.dirtyMedia.push({ path, content: btoa(binary) });
  return path;
}

function collect() {
  const data = state.content;
  document.querySelectorAll("[data-studio]").forEach((input) => { data.studio[input.dataset.studio] = input.value; });
  document.querySelectorAll("[data-social]").forEach((input) => { data.studio.socials[input.dataset.social][input.dataset.key] = input.value; });
  document.querySelectorAll("[data-home]").forEach((input) => {
    data.home[input.dataset.home] = input.dataset.home === "clients" ? input.value.split("\n").map((line) => line.trim()).filter(Boolean) : input.value;
  });
  document.querySelectorAll("[data-project]").forEach((card) => {
    const project = data.projects[card.dataset.project];
    card.querySelectorAll("[data-key]").forEach((input) => {
      project[input.dataset.key] = input.dataset.key === "home" ? input.value === "true" : input.value;
    });
    project.image = card.querySelector("[data-path]").value.trim();
  });
  const homeMedia = document.querySelectorAll("[data-panel=home] [data-media]");
  if (homeMedia[0]) data.home.heroImage = homeMedia[0].querySelector("[data-path]").value.trim();
  if (homeMedia[1]) data.home.showreel = homeMedia[1].querySelector("[data-path]").value.trim();
  document.querySelectorAll("[data-service]").forEach((card) => {
    const service = data.services[card.dataset.service];
    service.title = card.querySelector('[data-key=title]').value;
    service.description = card.querySelector('[data-key=description]').value;
    service.tags = card.querySelector('[data-key=tags]').value.split(",").map((tag) => tag.trim()).filter(Boolean);
    service.image = card.querySelector("[data-path]").value.trim();
  });
  data.about.headline = document.querySelector('[data-about=headline]')?.value || data.about.headline;
  data.about.intro = document.querySelector('[data-about=intro]')?.value || data.about.intro;
  const aboutMedia = document.querySelector("[data-panel=about] > [data-media] [data-path]");
  if (aboutMedia) data.about.image = aboutMedia.value.trim();
  document.querySelectorAll("[data-value]").forEach((card) => {
    data.about.values[card.dataset.value].title = card.querySelector('[data-key=title]').value;
    data.about.values[card.dataset.value].text = card.querySelector('[data-key=text]').value;
  });
  document.querySelectorAll("[data-crew]").forEach((card) => {
    const person = data.about.crew[card.dataset.crew];
    person.name = card.querySelector('[data-key=name]').value;
    person.role = card.querySelector('[data-key=role]').value;
    person.image = card.querySelector("[data-path]").value.trim();
  });
}

function setStatus(message, ok) {
  const status = $("#status");
  status.textContent = message;
  status.className = ok ? "ok" : "err";
}

async function github(path, options = {}) {
  const repo = $("#repo").value.trim();
  const token = $("#gh-token").value.trim() || sessionStorage.ghToken || "";
  if (!repo || !token) throw new Error("Enter the GitHub repository and token.");
  sessionStorage.ghToken = token;
  localStorage.repo = repo;
  const response = await fetch("https://api.github.com/repos/" + repo + path, Object.assign({}, options, {
    headers: Object.assign({ Authorization: "Bearer " + token, Accept: "application/vnd.github+json" }, options.headers || {})
  }));
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.message || "GitHub request failed");
  return data;
}

async function publishGithub() {
  const repo = $("#repo").value.trim();
  const branch = (await github("")).default_branch || "main";
  const ref = await github("/git/ref/heads/" + branch);
  const commit = await github("/git/commits/" + ref.object.sha);
  const files = [{ path: "content/site.json", content: btoa(unescape(encodeURIComponent(JSON.stringify(state.content, null, 2) + "\n"))) }].concat(state.dirtyMedia);
  const tree = [];
  for (const file of files) {
    const blob = await github("/git/blobs", { method: "POST", body: JSON.stringify({ content: file.content, encoding: "base64" }) });
    tree.push({ path: file.path, mode: "100644", type: "blob", sha: blob.sha });
  }
  const created = await github("/git/trees", { method: "POST", body: JSON.stringify({ base_tree: commit.tree.sha, tree }) });
  const next = await github("/git/commits", { method: "POST", body: JSON.stringify({ message: "Update site content from the admin dashboard", tree: created.sha, parents: [ref.object.sha] }) });
  await github("/git/refs/heads/" + branch, { method: "PATCH", body: JSON.stringify({ sha: next.sha }) });
  state.dirtyMedia = [];
  setStatus("Published to GitHub. The live site updates after Pages rebuilds.", true);
}

async function save() {
  collect();
  try {
    if (state.mode === "local") {
      await api("api/content", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify(state.content) });
      setStatus("Saved. Open the site to see the changes.", true);
    } else {
      await publishGithub();
    }
  } catch (error) {
    setStatus(error.message, false);
  }
}

async function openDashboard() {
  $("#login").hidden = true;
  $("#app").hidden = false;
  const response = await fetch("content/site.json", { cache: "no-store" });
  state.content = await response.json();
  render();
}

$("#login-btn").addEventListener("click", async () => {
  const error = $("#login-error");
  error.hidden = true;
  try {
    if (state.mode === "local") {
      const data = await api("api/login", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ password: $("#password").value }) });
      state.token = data.token;
    }
    await openDashboard();
  } catch (err) {
    error.textContent = err.message;
    error.hidden = false;
  }
});

$("#tabs").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  document.querySelectorAll("#tabs button").forEach((item) => item.setAttribute("aria-current", String(item === button)));
  document.querySelectorAll(".panel").forEach((panel) => panel.classList.toggle("on", panel.dataset.panel === button.dataset.tab));
});
$("#save").addEventListener("click", save);

detectMode().then((mode) => {
  state.mode = mode;
  if (mode === "github") {
    $("#login-note").textContent = "This hosted dashboard publishes through GitHub. Continue to edit, then add the repository and token on the Publish tab before saving.";
    $("#password").closest("label").hidden = true;
    $("#login-btn").textContent = "Continue";
  }
});
