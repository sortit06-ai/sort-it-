const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

const nav = $(".nav");
const menu = $(".menu");
menu?.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  document.body.classList.toggle("menu-open", open);
  menu.textContent = open ? "Close" : "Menu";
  menu.setAttribute("aria-expanded", String(open));
});

const grid = $(".workgrid");
if (grid) {
  $$(".filters .tag").forEach((tag) => tag.addEventListener("click", () => {
    $$(".filters .tag").forEach((x) => x.setAttribute("aria-pressed", String(x === tag)));
    grid.classList.add("fade");
    setTimeout(() => {
      const cat = tag.dataset.f;
      let n = 0;
      $$("[data-cat]", grid).forEach((card) => {
        const show = cat === "all" || card.dataset.cat === cat;
        card.hidden = !show;
        if (show) n += 1;
      });
      $("#empty").hidden = n > 0;
      grid.classList.remove("fade");
    }, 300);
  }));
  $("#more")?.addEventListener("click", (e) => {
    e.currentTarget.textContent = "All projects shown";
    e.currentTarget.disabled = true;
  });
}

const reel = $("#reel");
$$("[data-reel]").forEach((btn) => btn.addEventListener("click", (e) => {
  e.preventDefault();
  reel?.showModal();
}));
reel?.addEventListener("click", (e) => {
  if (e.target === reel) reel.close();
});

const form = $("#f");
if (form) {
  const dir = location.href.replace(/[?#].*$/, "").replace(/[^/]*$/, "");
  if (location.protocol.startsWith("http")) {
    const redirect = document.createElement("input");
    redirect.type = "hidden";
    redirect.name = "redirect";
    redirect.value = dir + "thank-you.html";
    form.append(redirect);
  }
  $$("#svc .tag").forEach((tag) => tag.addEventListener("click", () => {
    tag.setAttribute("aria-pressed", tag.getAttribute("aria-pressed") !== "true");
  }));
  $$("#bud .tag").forEach((tag) => tag.addEventListener("click", () => {
    const on = tag.getAttribute("aria-pressed") === "true";
    $$("#bud .tag").forEach((x) => x.setAttribute("aria-pressed", "false"));
    tag.setAttribute("aria-pressed", String(!on));
  }));
  form.noValidate = true;
  const err = $("#err");
  const btn = $("#btn");
  form.addEventListener("input", () => { err.hidden = true; });
  form.addEventListener("submit", (e) => {
    const bad = [...form.elements].find((el) => el.name && ((el.required && !el.value.trim()) || !el.validity.valid));
    const services = $$("#svc [aria-pressed=true]").map((x) => x.textContent.trim());
    const phoneOk = (form.elements.Phone.value.match(/\d/g) || []).length >= 10;
    const labels = { name: "Name", Phone: "Phone", email: "Email", message: "The brief" };
    const message = bad
      ? "Please check this field: " + (labels[bad.name] || bad.name) + "."
      : !phoneOk
        ? "Enter a phone number with at least 10 digits."
        : !services.length
          ? "Choose at least one option under “What are we sorting?”."
          : "";
    err.textContent = message;
    err.hidden = !message;
    if (message) {
      e.preventDefault();
      (bad || (!phoneOk ? form.elements.Phone : $("#svc .tag"))).focus();
      return;
    }
    form.elements.Services.value = services.join(", ");
    form.elements.Budget.value = $$("#bud [aria-pressed=true]").map((x) => x.textContent.trim()).join("");
    form.elements.subject.value = "New booking request from " + form.elements.name.value.trim();
    btn.disabled = true;
    btn.firstChild.textContent = "Sending…";
  });
  addEventListener("pageshow", () => {
    btn.disabled = false;
    btn.firstChild.textContent = "Send brief";
  });
}

if (document.body.dataset.page === "thanks") {
  $("#thanks-title")?.focus();
}
