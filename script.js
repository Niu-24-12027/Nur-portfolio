/* ==========================================================================
   Nurani Ansari — Portfolio Interactivity & Resume Project Data
   Update liveUrl / repoUrl on any project once hosted on GitHub or Vercel.
   ========================================================================== */

const PROJECTS = [
  {
    id: "sudoku-game",
    title: "Interactive Sudoku Game",
    category: "web",
    categoryLabel: "Web & Frontend",
    year: "MCA Project",
    summary:
      "Interactive browser-based Sudoku puzzle game built with HTML, CSS, and JavaScript featuring responsive grid controls and real-time validation.",
    problem:
      "Needed an engaging, clean puzzle interface in the browser where players can fill cells smoothly and verify rule constraints immediately.",
    solution:
      "Implemented a structured 9x9 grid layout with CSS, keyboard/click cell selection, and JavaScript constraint checking across rows, columns, and 3x3 subgrids.",
    highlights: [
      "Interactive 9x9 Sudoku board with clear 3x3 subgrid visual separation",
      "JavaScript validation logic checking row, column, and box rules",
      "Responsive styling so the puzzle remains playable across desktop and mobile screens"
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "DOM Manipulation"],
    liveUrl: "",
    repoUrl: "",
    previewVariant: "sudoku"
  },
  {
    id: "price-prediction",
    title: "Price Prediction Using Python Libraries",
    category: "python",
    categoryLabel: "Python & Data",
    year: "Python / ML",
    summary:
      "Predictive pricing model developed using Python libraries to analyze historical features, preprocess datasets, and estimate target prices.",
    problem:
      "Raw pricing datasets contain noisy or inconsistent features that make manual price estimation unreliable.",
    solution:
      "Built a structured Python workflow to clean data, explore feature correlations, and train a predictive model using standard Python data science libraries.",
    highlights: [
      "Structured data preprocessing and feature selection pipeline in Python",
      "Evaluated predicted values against actual price trends for accuracy",
      "Applied concepts reinforced during the AI & ML course at Noida International University"
    ],
    stack: ["Python", "Python Libraries", "Data Analysis", "Predictive Modeling"],
    liveUrl: "",
    repoUrl: "",
    previewVariant: "prediction"
  },
  {
    id: "data-visualization",
    title: "Data Visualization",
    category: "python",
    categoryLabel: "Python & Data",
    year: "Analytics",
    summary:
      "Exploratory data visualization project transforming structured datasets into clear charts, distributions, and comparative visual insights.",
    problem:
      "Large tabular datasets hide patterns and outliers that are difficult to interpret directly from raw rows and columns.",
    solution:
      "Designed visual summaries highlighting trends, distributions, and relationships to support clearer data-driven interpretation.",
    highlights: [
      "Clear visual representation of trends, distributions, and comparisons",
      "Structured data cleaning before plotting for accurate visual storytelling",
      "Focus on readable labels, clean scales, and actionable takeaways"
    ],
    stack: ["Python", "Data Visualization", "Data Cleaning", "Analytical Thinking"],
    liveUrl: "",
    repoUrl: "",
    previewVariant: "dataviz"
  },
  {
    id: "personal-portfolio",
    title: "Personal Developer Portfolio",
    category: "web",
    categoryLabel: "Web & Frontend",
    year: "2026",
    summary:
      "Full-stack personal portfolio built with semantic HTML, modern CSS, vanilla JavaScript, and a Python + SQLite backend for projects and contact storage.",
    problem:
      "Needed a fast, well-structured portfolio presenting resume credentials while storing project data and visitor inquiries persistently.",
    solution:
      "Built a responsive monochrome interface backed by a zero-dependency Python HTTP API and SQLite database with clean print-ready resume export.",
    highlights: [
      "Python + SQLite persistence for portfolio projects and contact inquiries",
      "Accessible project overview modal with keyboard Escape support",
      "Built-in print-friendly stylesheet for instant Resume PDF export"
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "Python", "SQLite"],
    liveUrl: "",
    repoUrl: "",
    previewVariant: "portfolio"
  }
];

let activeProjects = [...PROJECTS];

/* Minimalist monochrome architectural SVG previews for each project card */
function getProjectPreviewSvg(variant) {
  switch (variant) {
    case "sudoku":
      return `
        <svg viewBox="0 0 640 360" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="640" height="360" fill="#F4F4F5"/>
          <rect x="176" y="36" width="288" height="288" rx="12" fill="#FFFFFF" stroke="#0A0A0B" stroke-width="2"/>
          <line x1="272" y1="36" x2="272" y2="324" stroke="#0A0A0B" stroke-width="1.5"/>
          <line x1="368" y1="36" x2="368" y2="324" stroke="#0A0A0B" stroke-width="1.5"/>
          <line x1="176" y1="132" x2="464" y2="132" stroke="#0A0A0B" stroke-width="1.5"/>
          <line x1="176" y1="228" x2="464" y2="228" stroke="#0A0A0B" stroke-width="1.5"/>
          <line x1="208" y1="36" x2="208" y2="324" stroke="#E4E4E7"/>
          <line x1="240" y1="36" x2="240" y2="324" stroke="#E4E4E7"/>
          <line x1="304" y1="36" x2="304" y2="324" stroke="#E4E4E7"/>
          <line x1="336" y1="36" x2="336" y2="324" stroke="#E4E4E7"/>
          <line x1="400" y1="36" x2="400" y2="324" stroke="#E4E4E7"/>
          <line x1="432" y1="36" x2="432" y2="324" stroke="#E4E4E7"/>
          <line x1="176" y1="68" x2="464" y2="68" stroke="#E4E4E7"/>
          <line x1="176" y1="100" x2="464" y2="100" stroke="#E4E4E7"/>
          <line x1="176" y1="164" x2="464" y2="164" stroke="#E4E4E7"/>
          <line x1="176" y1="196" x2="464" y2="196" stroke="#E4E4E7"/>
          <line x1="176" y1="260" x2="464" y2="260" stroke="#E4E4E7"/>
          <line x1="176" y1="292" x2="464" y2="292" stroke="#E4E4E7"/>
          <rect x="272" y="132" width="32" height="32" fill="#EFF6FF"/>
          <rect x="272" y="132" width="32" height="32" stroke="#1D4ED8" stroke-width="1.5"/>
          <text x="192" y="58" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">5</text>
          <text x="224" y="58" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">3</text>
          <text x="288" y="58" text-anchor="middle" fill="#1D4ED8" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">7</text>
          <text x="352" y="90" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">9</text>
          <text x="416" y="122" text-anchor="middle" fill="#1D4ED8" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">6</text>
          <text x="288" y="154" text-anchor="middle" fill="#1D4ED8" font-family="JetBrains Mono, monospace" font-size="14" font-weight="700">4</text>
          <text x="320" y="186" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">8</text>
          <text x="224" y="218" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">2</text>
          <text x="384" y="250" text-anchor="middle" fill="#1D4ED8" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">1</text>
          <text x="448" y="314" text-anchor="middle" fill="#0A0A0B" font-family="JetBrains Mono, monospace" font-size="14" font-weight="600">9</text>
        </svg>`;
    case "prediction":
      return `
        <svg viewBox="0 0 640 360" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="640" height="360" fill="#F4F4F5"/>
          <rect x="64" y="42" width="512" height="276" rx="12" fill="#FFFFFF" stroke="#E4E4E7"/>
          <rect x="96" y="70" width="136" height="10" rx="4" fill="#0A0A0B"/>
          <rect x="96" y="88" width="88" height="8" rx="4" fill="#A1A1AA"/>
          <rect x="444" y="68" width="98" height="26" rx="13" fill="#EFF6FF" stroke="#BFDBFE"/>
          <rect x="462" y="77" width="62" height="8" rx="4" fill="#1D4ED8"/>
          <line x1="104" y1="276" x2="536" y2="276" stroke="#D4D4D8" stroke-width="1.5"/>
          <line x1="104" y1="126" x2="104" y2="276" stroke="#D4D4D8" stroke-width="1.5"/>
          <line x1="104" y1="226" x2="536" y2="226" stroke="#F4F4F5"/>
          <line x1="104" y1="176" x2="536" y2="176" stroke="#F4F4F5"/>
          <circle cx="146" cy="252" r="5" fill="#71717A"/>
          <circle cx="192" cy="230" r="5" fill="#71717A"/>
          <circle cx="242" cy="222" r="5" fill="#71717A"/>
          <circle cx="290" cy="196" r="5" fill="#71717A"/>
          <circle cx="338" cy="188" r="5" fill="#71717A"/>
          <circle cx="390" cy="160" r="5" fill="#71717A"/>
          <circle cx="446" cy="150" r="5" fill="#71717A"/>
          <path d="M124 262L506 130" stroke="#1D4ED8" stroke-width="3" stroke-linecap="round"/>
          <circle cx="506" cy="130" r="7" fill="#1D4ED8"/>
          <circle cx="506" cy="130" r="13" stroke="#1D4ED8" stroke-opacity="0.25" stroke-width="3"/>
        </svg>`;
    case "dataviz":
      return `
        <svg viewBox="0 0 640 360" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="640" height="360" fill="#F4F4F5"/>
          <rect x="64" y="42" width="320" height="276" rx="12" fill="#FFFFFF" stroke="#E4E4E7"/>
          <rect x="90" y="68" width="120" height="10" rx="4" fill="#0A0A0B"/>
          <rect x="98" y="210" width="32" height="78" rx="6" fill="#E4E4E7"/>
          <rect x="146" y="168" width="32" height="120" rx="6" fill="#D4D4D8"/>
          <rect x="194" y="132" width="32" height="156" rx="6" fill="#1D4ED8"/>
          <rect x="242" y="182" width="32" height="106" rx="6" fill="#D4D4D8"/>
          <rect x="290" y="114" width="32" height="174" rx="6" fill="#0A0A0B"/>
          <rect x="404" y="42" width="172" height="128" rx="12" fill="#FFFFFF" stroke="#E4E4E7"/>
          <circle cx="490" cy="106" r="38" stroke="#E4E4E7" stroke-width="14"/>
          <path d="M490 68 A38 38 0 0 1 528 106" stroke="#1D4ED8" stroke-width="14" stroke-linecap="round"/>
          <rect x="404" y="190" width="172" height="128" rx="12" fill="#FFFFFF" stroke="#E4E4E7"/>
          <rect x="428" y="218" width="84" height="10" rx="4" fill="#0A0A0B"/>
          <path d="M428 282L456 264L486 270L518 242L552 248" stroke="#1D4ED8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>`;
    default:
      return `
        <svg viewBox="0 0 640 360" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="640" height="360" fill="#F4F4F5"/>
          <rect x="74" y="38" width="492" height="284" rx="12" fill="#FFFFFF" stroke="#E4E4E7"/>
          <rect x="74" y="38" width="492" height="40" rx="12" fill="#FAFAFA"/>
          <line x1="74" y1="78" x2="566" y2="78" stroke="#E4E4E7"/>
          <circle cx="98" cy="58" r="5" fill="#D4D4D8"/>
          <circle cx="116" cy="58" r="5" fill="#D4D4D8"/>
          <circle cx="134" cy="58" r="5" fill="#D4D4D8"/>
          <rect x="236" y="49" width="168" height="18" rx="9" fill="#FFFFFF" stroke="#E4E4E7"/>
          <rect x="114" y="108" width="210" height="18" rx="4" fill="#0A0A0B"/>
          <rect x="114" y="142" width="412" height="10" rx="4" fill="#D4D4D8"/>
          <rect x="114" y="164" width="360" height="10" rx="4" fill="#D4D4D8"/>
          <rect x="114" y="200" width="130" height="84" rx="8" fill="#EFF6FF" stroke="#BFDBFE"/>
          <rect x="256" y="200" width="130" height="84" rx="8" fill="#FAFAFA" stroke="#E4E4E7"/>
          <rect x="398" y="200" width="128" height="84" rx="8" fill="#FAFAFA" stroke="#E4E4E7"/>
        </svg>`;
  }
}

document.documentElement.classList.add("js-enabled");

document.addEventListener("DOMContentLoaded", () => {
  const projectsGrid = document.getElementById("projects-grid");
  const filterButtons = document.querySelectorAll(".filter-btn");
  const modal = document.getElementById("project-modal");
  const modalClose = document.getElementById("modal-close");
  const menuToggle = document.querySelector(".menu-toggle");
  const mobileMenu = document.getElementById("mobile-menu");
  const toastEl = document.getElementById("toast");
  const contactForm = document.getElementById("contact-form");
  const formStatus = document.getElementById("form-status");
  const yearEl = document.getElementById("current-year");

  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  let activeFilter = "all";
  let lastFocusedTrigger = null;
  let toastTimeoutId = null;

  function showToast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.hidden = false;
    window.clearTimeout(toastTimeoutId);
    toastTimeoutId = window.setTimeout(() => {
      toastEl.hidden = true;
    }, 2600);
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderProjects(filter) {
    if (!projectsGrid) return;
    const filtered =
      filter === "all"
        ? activeProjects
        : activeProjects.filter((project) => project.category === filter);

    projectsGrid.innerHTML = "";

    filtered.forEach((project) => {
      const card = document.createElement("article");
      card.className = "project-card";

      const stackItems = project.stack
        .map((tech) => `<li>${escapeHtml(tech)}</li>`)
        .join("");

      const externalLinksHtml =
        project.liveUrl || project.repoUrl
          ? `<div class="card-external-links">
              ${project.liveUrl ? `<a href="${escapeHtml(project.liveUrl)}" target="_blank" rel="noopener noreferrer">Live ↗</a>` : ""}
              ${project.repoUrl ? `<a href="${escapeHtml(project.repoUrl)}" target="_blank" rel="noopener noreferrer">Code ↗</a>` : ""}
            </div>`
          : `<span class="project-scope-label">Resume Project</span>`;

      card.innerHTML = `
        <div class="project-thumb" aria-hidden="true">
          ${getProjectPreviewSvg(project.previewVariant)}
        </div>
        <div class="project-body">
          <div class="project-meta">
            <span class="mono-tag">${escapeHtml(project.categoryLabel)}</span>
            <span class="project-year">${escapeHtml(project.year)}</span>
          </div>
          <h3 class="project-title">${escapeHtml(project.title)}</h3>
          <p class="project-desc">${escapeHtml(project.summary)}</p>
          <ul class="tag-list">${stackItems}</ul>
          <div class="project-footer">
            <button type="button" class="card-link-btn" data-project-id="${escapeHtml(project.id)}">
              Project Overview <span aria-hidden="true">→</span>
            </button>
            ${externalLinksHtml}
          </div>
        </div>
      `;

      projectsGrid.appendChild(card);
    });
  }

  function openProjectModal(projectId, triggerEl) {
    const project = activeProjects.find((item) => item.id === projectId);
    if (!project || !modal) return;

    lastFocusedTrigger = triggerEl || document.activeElement;

    document.getElementById("modal-category").textContent =
      `${project.categoryLabel.toUpperCase()} · ${project.year}`;
    document.getElementById("modal-title").textContent = project.title;
    document.getElementById("modal-preview").innerHTML = getProjectPreviewSvg(
      project.previewVariant
    );
    document.getElementById("modal-summary").textContent = project.summary;
    document.getElementById("modal-problem").textContent = project.problem;
    document.getElementById("modal-solution").textContent = project.solution;

    const highlightsList = document.getElementById("modal-highlights");
    highlightsList.innerHTML = project.highlights
      .map((point) => `<li>${escapeHtml(point)}</li>`)
      .join("");

    const stackEl = document.getElementById("modal-stack");
    stackEl.innerHTML = project.stack
      .map((tech) => `<span>${escapeHtml(tech)}</span>`)
      .join("");

    const liveLink = document.getElementById("modal-live-link");
    const repoLink = document.getElementById("modal-repo-link");
    const modalFooter = document.getElementById("modal-footer");

    if (liveLink) {
      liveLink.hidden = !project.liveUrl;
      if (project.liveUrl) liveLink.href = project.liveUrl;
    }
    if (repoLink) {
      repoLink.hidden = !project.repoUrl;
      if (project.repoUrl) repoLink.href = project.repoUrl;
    }
    if (modalFooter) {
      modalFooter.hidden = !project.liveUrl && !project.repoUrl;
    }

    modal.hidden = false;
    document.body.style.overflow = "hidden";
    modalClose.focus();
  }

  function closeProjectModal() {
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    document.body.style.overflow = "";
    if (lastFocusedTrigger && typeof lastFocusedTrigger.focus === "function") {
      lastFocusedTrigger.focus();
    }
  }

  let currentProfileEmail = "ansarinurani232@gmail.com";

  function applyProfile(profile) {
    if (!profile) return;
    currentProfileEmail = profile.email || currentProfileEmail;

    const setText = (id, value) => {
      const el = document.getElementById(id);
      if (el && value !== undefined) el.textContent = value;
    };

    if (profile.full_name) {
      document.title = `${profile.full_name} — Portfolio`;
    }
    setText("brand-initials", profile.brand_initials || "NA");
    setText("brand-full-name", profile.full_name);
    setText("hero-availability", profile.availability_text);
    setText("hero-subtitle", profile.hero_bio);
    setText("hero-qualification", profile.qualification);
    setText("hero-core-stack", profile.core_stack);
    setText("hero-location", profile.location);
    setText("about-lead", profile.summary_lead);
    setText("about-body-1", profile.summary_body_1);
    setText("about-body-2", profile.summary_body_2);
    setText("detail-languages", profile.languages);
    setText("detail-location", profile.location);
    setText("detail-nationality", profile.nationality);
    setText("detail-dob", profile.dob);
    setText("contact-desc", profile.contact_desc);
    setText("contact-location-badge", profile.location);
    setText("cert-title", profile.cert_title);
    setText("cert-desc", profile.cert_desc);

    const heroTitle = document.getElementById("hero-title");
    if (heroTitle) {
      heroTitle.innerHTML = `${escapeHtml(profile.headline_prefix)} <span class="hero-highlight">${escapeHtml(profile.headline_highlight)}</span> ${escapeHtml(profile.headline_suffix)}`;
    }

    const certMeta = document.getElementById("cert-meta");
    if (certMeta) {
      const pills = [profile.cert_duration, profile.cert_issuer].filter(Boolean);
      certMeta.innerHTML = pills
        .map((pill) => `<span class="cert-pill">${escapeHtml(pill)}</span>`)
        .join("");
    }

    const emailHeroBtn = document.getElementById("copy-email-hero");
    const emailContactBtn = document.getElementById("copy-email-contact");
    const emailLink = document.getElementById("contact-email-link");
    if (emailHeroBtn) emailHeroBtn.dataset.email = currentProfileEmail;
    if (emailContactBtn) emailContactBtn.dataset.email = currentProfileEmail;
    if (emailLink) {
      emailLink.href = `mailto:${currentProfileEmail}`;
      emailLink.textContent = currentProfileEmail;
    }

    const phoneVal = profile.phone || "+91 8789934200";
    const phoneBtn = document.getElementById("copy-phone-contact");
    const phoneLink = document.getElementById("contact-phone-link");
    if (phoneBtn) phoneBtn.dataset.phone = phoneVal;
    if (phoneLink) {
      phoneLink.href = `tel:${phoneVal.replace(/\s+/g, "")}`;
      phoneLink.textContent = phoneVal;
    }

    const linkedinLink = document.getElementById("contact-linkedin-link");
    if (linkedinLink && profile.linkedin_url) {
      linkedinLink.href = profile.linkedin_url;
      linkedinLink.textContent =
        profile.linkedin_url.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "") + " ↗";
    }

    const aboutLinks = document.getElementById("about-links");
    if (aboutLinks) {
      const links = [];
      if (profile.linkedin_url) {
        links.push(`<a href="${escapeHtml(profile.linkedin_url)}" target="_blank" rel="noopener noreferrer" class="text-link">LinkedIn ↗</a>`);
      }
      if (profile.github_url) {
        links.push(`<a href="${escapeHtml(profile.github_url)}" target="_blank" rel="noopener noreferrer" class="text-link">GitHub ↗</a>`);
      }
      links.push(`<a href="mailto:${escapeHtml(currentProfileEmail)}" class="text-link">Email Me ↗</a>`);
      if (phoneVal) {
        links.push(`<a href="tel:${escapeHtml(phoneVal.replace(/\s+/g, ""))}" class="text-link">${escapeHtml(phoneVal)} ↗</a>`);
      }
      aboutLinks.innerHTML = links.join("");
    }

    const footerCopy = document.getElementById("footer-copy");
    if (footerCopy) {
      const year = String(new Date().getFullYear());
      footerCopy.innerHTML = `&copy; <span id="current-year">${escapeHtml(year)}</span> ${escapeHtml(profile.full_name)} · ${escapeHtml(profile.location)}.`;
    }
  }

  function renderSkills(skills) {
    const grid = document.getElementById("skills-grid");
    if (!grid || !Array.isArray(skills)) return;
    grid.innerHTML = skills
      .map((skill) => {
        const tags = (skill.items || []).map((item) => `<li>${escapeHtml(item)}</li>`).join("");
        return `
          <article class="capability-card">
            <div class="capability-top">
              <span class="mono-tag">${escapeHtml(skill.groupTag)}</span>
              <h3>${escapeHtml(skill.title)}</h3>
            </div>
            <p class="capability-desc">${escapeHtml(skill.description)}</p>
            <ul class="tag-list">${tags}</ul>
          </article>
        `;
      })
      .join("");
  }

  function renderEducation(education) {
    const timeline = document.getElementById("education-timeline");
    if (!timeline || !Array.isArray(education)) return;
    timeline.innerHTML = education
      .map((edu) => {
        const bullets = (edu.highlights || []).length
          ? `<ul class="bullet-list">${edu.highlights.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}</ul>`
          : "";
        return `
          <article class="timeline-item">
            <div class="timeline-meta">
              <span class="timeline-period">${escapeHtml(edu.period)}</span>
              <span class="timeline-location">${escapeHtml(edu.location)}</span>
            </div>
            <div class="timeline-body">
              <h3>${escapeHtml(edu.degree)} <span class="company-sep">·</span> <span class="company-name">${escapeHtml(edu.institution)}</span></h3>
              ${edu.description ? `<p>${escapeHtml(edu.description)}</p>` : ""}
              ${bullets}
            </div>
          </article>
        `;
      })
      .join("");
  }

  renderProjects(activeFilter);

  const isHttpOrigin =
    window.location.protocol === "http:" || window.location.protocol === "https:";

  if (isHttpOrigin) {
    fetch("/api/portfolio")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (!data || !data.ok) return;
        if (data.profile) applyProfile(data.profile);
        if (Array.isArray(data.skills)) renderSkills(data.skills);
        if (Array.isArray(data.education)) renderEducation(data.education);
        if (Array.isArray(data.projects)) {
          activeProjects = data.projects;
          renderProjects(activeFilter);
        }
      })
      .catch(() => {
        // Keep embedded fallback content when backend is unavailable.
      });
  }

  filterButtons.forEach((button) => {
    button.addEventListener("click", () => {
      activeFilter = button.dataset.filter || "all";
      filterButtons.forEach((btn) => {
        const isSelected = btn === button;
        btn.classList.toggle("is-active", isSelected);
        btn.setAttribute("aria-selected", String(isSelected));
      });
      renderProjects(activeFilter);
    });
  });

  if (projectsGrid) {
    projectsGrid.addEventListener("click", (event) => {
      const btn = event.target.closest("[data-project-id]");
      if (!btn) return;
      openProjectModal(btn.dataset.projectId, btn);
    });
  }

  if (modalClose) {
    modalClose.addEventListener("click", closeProjectModal);
  }

  if (modal) {
    modal.addEventListener("click", (event) => {
      if (event.target === modal) {
        closeProjectModal();
      }
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeProjectModal();
    }
  });

  /* Mobile Menu */
  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener("click", () => {
      const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
      menuToggle.setAttribute("aria-expanded", String(!isExpanded));
      mobileMenu.hidden = isExpanded;
    });

    mobileMenu.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        menuToggle.setAttribute("aria-expanded", "false");
        mobileMenu.hidden = true;
      });
    });
  }

  /* Copy Email & Phone Buttons */
  function attachCopyAction(elementId, dataKey, fallbackValue, label) {
    const btn = document.getElementById(elementId);
    if (!btn) return;
    btn.addEventListener("click", async () => {
      const value = btn.dataset[dataKey] || fallbackValue;
      try {
        await navigator.clipboard.writeText(value);
        showToast(`Copied ${value}`);
      } catch {
        showToast(`${label}: ${value}`);
      }
    });
  }

  attachCopyAction("copy-email-hero", "email", "ansarinurani232@gmail.com", "Email");
  attachCopyAction("copy-email-contact", "email", "ansarinurani232@gmail.com", "Email");
  attachCopyAction("copy-phone-contact", "phone", "+91 8789934200", "Phone");

  /* Print / Save Resume */
  ["print-resume-btn", "print-resume-hero"].forEach((id) => {
    const btn = document.getElementById(id);
    if (!btn) return;
    btn.addEventListener("click", () => {
      window.print();
    });
  });

  /* Contact Form Validation & Python + SQLite API Submission */
  if (contactForm && formStatus) {
    const submitBtn = contactForm.querySelector('button[type="submit"]');

    contactForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const name = contactForm.name.value.trim();
      const email = contactForm.email.value.trim();
      const message = contactForm.message.value.trim();

      if (!name || !email || !message) {
        formStatus.textContent = "Please fill in your name, email, and message.";
        formStatus.className = "form-status is-error";
        return;
      }

      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        formStatus.textContent = "Please enter a valid email address.";
        formStatus.className = "form-status is-error";
        return;
      }

      if (isHttpOrigin) {
        if (submitBtn) submitBtn.disabled = true;
        formStatus.textContent = "Saving message...";
        formStatus.className = "form-status";

        try {
          const response = await fetch("/api/contact", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, email, message })
          });
          const data = await response.json().catch(() => ({}));

          if (response.ok && data.ok) {
            formStatus.textContent =
              `Thanks, ${name}! Message #${data.id} saved in SQLite database.`;
            formStatus.className = "form-status is-success";
            showToast("Message saved to database");
            contactForm.reset();
            return;
          }

          if (response.status === 400 && data.error) {
            formStatus.textContent = data.error;
            formStatus.className = "form-status is-error";
            return;
          }
        } catch {
          // Fall back to mailto draft if backend isn't reachable.
        } finally {
          if (submitBtn) submitBtn.disabled = false;
        }
      }

      const subject = encodeURIComponent(`Portfolio Inquiry from ${name}`);
      const body = encodeURIComponent(`Name: ${name}\nEmail: ${email}\n\n${message}`);
      window.location.href = `mailto:${currentProfileEmail}?subject=${subject}&body=${body}`;

      formStatus.textContent =
        `Thanks, ${name}! Opening your email app to send to ${currentProfileEmail}.`;
      formStatus.className = "form-status is-success";
      showToast("Email draft ready");
      contactForm.reset();
    });
  }

  /* Scroll Reveal with IntersectionObserver */
  const revealElements = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08 }
    );
    revealElements.forEach((el) => observer.observe(el));
  } else {
    revealElements.forEach((el) => el.classList.add("is-visible"));
  }

  /* Active Section Highlighting in Header Nav */
  const navLinks = document.querySelectorAll(".desktop-nav .nav-link");
  const sections = document.querySelectorAll("main section[id]");
  if ("IntersectionObserver" in window && sections.length && navLinks.length) {
    const navObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const id = entry.target.getAttribute("id");
          navLinks.forEach((link) => {
            link.classList.toggle("is-active", link.getAttribute("href") === `#${id}`);
          });
        });
      },
      { rootMargin: "-35% 0px -55% 0px" }
    );
    sections.forEach((section) => navObserver.observe(section));
  }
});
