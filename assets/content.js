const pageName = location.pathname.split("/").pop() || "index.html";

function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
}

function mediaUrl(path) {
  if (!path) return "";
  if (/^https?:\/\//.test(path) || path.startsWith("data:")) return path;
  return path.replace(/^\//, "");
}

function setText(el, value) {
  if (el && value != null) el.textContent = value;
}

function fillMedia(box, src, alt) {
  if (!box || !src) return;
  const url = mediaUrl(src);
  const video = /\.(mp4|webm|mov)(\?|$)/i.test(url);
  box.querySelectorAll("img,video").forEach((node) => node.remove());
  const media = document.createElement(video ? "video" : "img");
  media.src = url;
  if (video) {
    media.muted = true;
    media.loop = true;
    media.playsInline = true;
    media.autoplay = true;
  } else {
    media.alt = alt || "";
  }
  box.prepend(media);
  box.classList.add("has-media");
}

function applyStudio(data) {
  const studio = data.studio || {};
  document.querySelectorAll(".fcols").forEach((footer) => {
    const cols = footer.children;
    if (cols[0]?.querySelector("p")) setText(cols[0].querySelector("p"), studio.tagline);
    const follow = cols[2];
    if (follow && studio.socials) {
      follow.querySelectorAll("a").forEach((link, i) => {
        const social = studio.socials[i];
        if (!social) return;
        link.textContent = social.label;
        link.href = social.url || "#";
      });
    }
    const studioCol = cols[3];
    if (studioCol) {
      const email = studioCol.querySelector("a");
      const lines = studioCol.querySelectorAll("p");
      if (email && studio.email) {
        email.textContent = studio.email;
        email.href = "mailto:" + studio.email;
      }
      if (lines[0]) setText(lines[0], studio.phone);
      if (lines[1]) setText(lines[1], studio.city);
    }
  });
  document.querySelectorAll(".info a[href^='mailto:']").forEach((link) => {
    if (!studio.email) return;
    link.textContent = studio.email;
    link.href = "mailto:" + studio.email;
  });
  document.querySelectorAll(".info a[href^='tel:']").forEach((link) => {
    if (studio.phone) link.textContent = studio.phone;
  });
  document.querySelectorAll(".info p").forEach((line) => {
    if (line.textContent.includes("City") || line.previousElementSibling?.textContent === "Studio") setText(line, studio.city);
  });
}

function cardMarkup(project, home, index) {
  const ratio = home ? (index % 3 === 0 ? "845/540" : "411/560") : "628/420";
  const image = project.image
    ? `<img src="${esc(mediaUrl(project.image))}" alt="${esc(project.title)}">`
    : `<span>Project still</span>`;
  return `<a class="card${home ? " home-card" : ""}" href="case-study.html" data-cat="${esc(project.filter || "")}"><div class="ph${project.image ? " has-media" : ""}" style="aspect-ratio:${ratio}">${image}</div><div class="meta"><div class="t">${esc(project.title)}</div><div class="y">${esc(project.year)}</div></div><div class="meta-sub">${esc(project.category)}</div></a>`;
}

function applyHome(data) {
  const home = data.home || {};
  const title = document.querySelector(".hero h1");
  if (title && home.headline) {
    const lines = home.headline.split("\n");
    title.innerHTML = lines.map((line) => esc(line)).join("<br>") + '<span class="dot"></span>';
  }
  const foot = document.querySelectorAll(".hero .foot span");
  if (foot[0]) setText(foot[0], home.kicker);
  if (foot[1]) setText(foot[1], home.reelMeta);
  const intros = document.querySelectorAll("main .lead");
  if (intros[0] && home.intro) setText(intros[0], home.intro);
  if (intros[1] && home.introMobile) setText(intros[1], home.introMobile);
  fillMedia(document.querySelector(".hero .ph"), home.heroImage, "Hero reel");
  const reelBtn = document.querySelector(".reel .btn");
  if (reelBtn && home.showreelLabel) reelBtn.childNodes[0].textContent = home.showreelLabel + " ";
  const dialog = document.querySelector("#reel .dialog-in");
  if (dialog && home.showreel) {
    dialog.querySelector("p")?.remove();
    if (!dialog.querySelector("video")) {
      const video = document.createElement("video");
      video.src = mediaUrl(home.showreel);
      video.controls = true;
      video.playsInline = true;
      dialog.insertBefore(video, dialog.querySelector("form"));
    }
  }
  const logos = document.querySelector(".logos");
  if (logos && home.clients) {
    logos.innerHTML = home.clients.map((name) => `<div>${esc(name)}</div>`).join("");
  }
  const homeProjects = (data.projects || []).filter((project) => project.home);
  const grids = document.querySelectorAll(".home-work");
  if (grids.length && homeProjects.length) {
    grids[0].innerHTML = homeProjects.slice(0, 2).map((project, index) => cardMarkup(project, true, index)).join("");
    if (grids[1]) grids[1].innerHTML = homeProjects.slice(2, 4).map((project, index) => {
      const html = cardMarkup(project, true, index + 2);
      return index === 1 ? html.replace('class="card home-card"', 'class="card home-card desk-only"') : html;
    }).join("");
  }
  const rows = document.querySelector(".rows");
  if (rows && data.services) {
    rows.innerHTML = data.services.map((service, i) => `<a class="row" href="services.html"><span class="n">${String(i + 1).padStart(2, "0")}</span><h3>${esc(service.title)}</h3><p>${esc(service.description)}</p><span class="arr">→</span></a>`).join("");
  }
}

function applyWork(data) {
  const grid = document.querySelector(".workgrid");
  if (!grid || !data.projects) return;
  grid.innerHTML = data.projects.map((project) => cardMarkup(project, false)).join("");
}

function applyServices(data) {
  const blocks = document.querySelectorAll(".svc");
  (data.services || []).forEach((service, i) => {
    const block = blocks[i];
    if (!block) return;
    setText(block.querySelector("h2"), service.title);
    setText(block.querySelector("p"), service.description);
    const tags = block.querySelector(".tags");
    if (tags && service.tags) tags.innerHTML = service.tags.map((tag) => `<span class="chip">${esc(tag)}</span>`).join("");
    fillMedia(block.querySelector(".ph"), service.image, service.title);
  });
}

function applyAbout(data) {
  const about = data.about || {};
  const title = document.querySelector("main h1.display");
  if (title && about.headline) title.innerHTML = about.headline.split("\n").map(esc).join("<br>") + '<span class="dot"></span>';
  const intro = document.querySelector("main .lead");
  if (intro && about.intro) setText(intro, about.intro);
  fillMedia(document.querySelector("main .reel .ph"), about.image, "Studio");
  document.querySelectorAll(".g3 > div").forEach((block, i) => {
    const value = about.values?.[i];
    if (!value) return;
    setText(block.querySelector("h2"), value.title);
    setText(block.querySelector("p"), value.text);
  });
  document.querySelectorAll(".g4 > div").forEach((block, i) => {
    const person = about.crew?.[i];
    if (!person) return;
    const name = block.querySelector("div[style*='Red Hat']");
    const role = block.querySelector(".label");
    setText(name, person.name);
    setText(role, person.role);
    fillMedia(block.querySelector(".ph"), person.image, person.name);
  });
}

async function applyContent() {
  try {
    const response = await fetch("content/site.json", { cache: "no-store" });
    if (!response.ok) return;
    const data = await response.json();
    applyStudio(data);
    if (pageName === "index.html" || pageName === "") applyHome(data);
    if (pageName === "work.html") applyWork(data);
    if (pageName === "services.html") applyServices(data);
    if (pageName === "about.html") applyAbout(data);
  } catch (error) {
    console.warn("Site content could not be loaded", error);
  }
}

applyContent();
