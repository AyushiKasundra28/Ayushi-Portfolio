/* ==========================================================================
   Ayushi Kasundra — Django Portfolio Interactive Scripts
   ========================================================================== */

function setupThemeToggle() {
  const toggleBtn = document.getElementById("theme-toggle");
  const root = document.documentElement;
  const metaTheme = document.querySelector('meta[name="theme-color"]');

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (metaTheme) {
      metaTheme.setAttribute("content", theme === "light" ? "#f8fafc" : "#0b1120");
    }
    try {
      localStorage.setItem("ak-portfolio-theme", theme);
    } catch (e) {}
  }

  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const current = root.getAttribute("data-theme") === "light" ? "light" : "dark";
      applyTheme(current === "dark" ? "light" : "dark");
    });
  }
}

function setupMobileMenu() {
  const menuBtn = document.getElementById("mobile-menu-toggle");
  const drawer = document.getElementById("mobile-drawer");
  if (!menuBtn || !drawer) return;

  function setMenuOpen(isOpen) {
    drawer.hidden = !isOpen;
    menuBtn.setAttribute("aria-expanded", String(isOpen));
  }

  menuBtn.addEventListener("click", () => setMenuOpen(drawer.hidden));

  drawer.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setMenuOpen(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !drawer.hidden) {
      setMenuOpen(false);
    }
  });
}

function setupScrollEffects() {
  const revealEls = document.querySelectorAll(".reveal");
  const navLinks = document.querySelectorAll(".desktop-nav .nav-link, .mobile-nav .mobile-nav-link");
  const sections = document.querySelectorAll("main section[id]");

  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -30px 0px" }
    );
    revealEls.forEach((el) => revealObserver.observe(el));

    const spyObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute("id");
            navLinks.forEach((link) => {
              const href = link.getAttribute("href") || "";
              link.classList.toggle("active", href.endsWith(`#${id}`));
            });
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px" }
    );
    sections.forEach((sec) => spyObserver.observe(sec));
  } else {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }
}

let toastTimer = null;
function showToast(message) {
  const toast = document.getElementById("toast");
  if (!toast) return;
  toast.textContent = message;
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toast.hidden = true;
  }, 2600);
}

function setupCopyEmail() {
  const copyBtn = document.getElementById("copy-email-btn");
  if (!copyBtn) return;

  copyBtn.addEventListener("click", async () => {
    const email = copyBtn.getAttribute("data-email") || "kasundraayushi97@gmail.com";
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(email);
      } else {
        const temp = document.createElement("textarea");
        temp.value = email;
        document.body.appendChild(temp);
        temp.select();
        document.execCommand("copy");
        document.body.removeChild(temp);
      }
      showToast("Email copied to clipboard!");
    } catch (e) {
      showToast(email);
    }
  });
}

function setupProjectModal() {
  const modal = document.getElementById("project-modal");
  const closeBtn = document.getElementById("modal-close");
  const categoryEl = document.getElementById("modal-category");
  const titleEl = document.getElementById("modal-title");
  const bodyEl = document.getElementById("modal-body");
  let lastFocused = null;

  if (!modal || !categoryEl || !titleEl || !bodyEl) return;

  function closeModal() {
    if (modal.hidden) return;
    modal.hidden = true;
    document.body.style.overflow = "";
    if (lastFocused && typeof lastFocused.focus === "function") {
      lastFocused.focus();
    }
  }

  document.querySelectorAll(".js-project-details").forEach((btn) => {
    btn.addEventListener("click", () => {
      lastFocused = document.activeElement;
      categoryEl.textContent = btn.dataset.category || "";
      titleEl.textContent = btn.dataset.title || "";
      bodyEl.innerHTML = "";

      const summaryP = document.createElement("p");
      summaryP.textContent = btn.dataset.summary || "";
      bodyEl.appendChild(summaryP);

      const highlights = (btn.dataset.highlights || "")
        .split(/\r?\n/)
        .map((s) => s.trim())
        .filter(Boolean);

      if (highlights.length) {
        const h4 = document.createElement("h4");
        h4.textContent = "Key Contributions & Features";
        bodyEl.appendChild(h4);

        const ul = document.createElement("ul");
        highlights.forEach((item) => {
          const li = document.createElement("li");
          li.textContent = item;
          ul.appendChild(li);
        });
        bodyEl.appendChild(ul);
      }

      const techList = (btn.dataset.tech || "")
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);

      if (techList.length) {
        const h4Tech = document.createElement("h4");
        h4Tech.textContent = "Technologies Used";
        bodyEl.appendChild(h4Tech);

        const tags = document.createElement("div");
        tags.className = "tech-tags";
        techList.forEach((tech) => {
          const span = document.createElement("span");
          span.className = "tech-tag";
          span.textContent = tech;
          tags.appendChild(span);
        });
        bodyEl.appendChild(tags);
      }

      if (btn.dataset.note) {
        const noteP = document.createElement("p");
        noteP.textContent = `Note: ${btn.dataset.note}`;
        bodyEl.appendChild(noteP);
      }

      if (btn.dataset.url) {
        const link = document.createElement("a");
        link.className = "btn btn-secondary btn-sm";
        link.href = btn.dataset.url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.textContent = "Visit GitHub Profile";
        bodyEl.appendChild(link);
      }

      modal.hidden = false;
      document.body.style.overflow = "hidden";
      if (closeBtn) closeBtn.focus();
    });
  });

  if (closeBtn) closeBtn.addEventListener("click", closeModal);
  modal.addEventListener("click", (event) => {
    if (event.target === modal) closeModal();
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeModal();
  });
}

document.addEventListener("DOMContentLoaded", () => {
  setupThemeToggle();
  setupMobileMenu();
  setupScrollEffects();
  setupCopyEmail();
  setupProjectModal();
});
