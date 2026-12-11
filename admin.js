/* ==========================================================================
   Nurani Ansari — Enter Data Studio (admin.js)
   Manages profile, projects, skills, education, and contact messages in SQLite.
   ========================================================================== */

document.addEventListener("DOMContentLoaded", () => {
  const tabButtons = document.querySelectorAll("[data-tab]");
  const panels = document.querySelectorAll("[data-panel]");
  const toastEl = document.getElementById("toast");

  const profileForm = document.getElementById("profile-form");
  const profileStatus = document.getElementById("profile-status");
  const projectForm = document.getElementById("project-form");
  const projectStatus = document.getElementById("project-status");
  const skillForm = document.getElementById("skill-form");
  const skillStatus = document.getElementById("skill-status");
  const educationForm = document.getElementById("education-form");
  const educationStatus = document.getElementById("education-status");

  const projectsList = document.getElementById("admin-projects-list");
  const skillsList = document.getElementById("admin-skills-list");
  const educationList = document.getElementById("admin-education-list");
  const messagesList = document.getElementById("admin-messages-list");
  const refreshMessagesBtn = document.getElementById("refresh-messages-btn");

  let toastTimer = null;

  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.hidden = false;
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toastEl.hidden = true;
    }, 2600);
  }

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function setStatus(el, text, kind = "") {
    if (!el) return;
    el.textContent = text;
    el.className = kind ? `form-status ${kind}` : "form-status";
  }

  /* Tab Switching */
  tabButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.tab;
      tabButtons.forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-selected", String(active));
      });
      panels.forEach((panel) => {
        panel.hidden = panel.dataset.panel !== target;
      });
    });
  });

  async function apiRequest(url, options = {}) {
    const res = await fetch(url, {
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok || !data.ok) {
      throw new Error(data.error || `Request failed (${res.status})`);
    }
    return data;
  }

  function populateProfileForm(profile) {
    if (!profileForm || !profile) return;
    Object.entries(profile).forEach(([key, value]) => {
      const field = profileForm.elements.namedItem(key);
      if (field && "value" in field) {
        field.value = value || "";
      }
    });
  }

  function renderAdminProjects(projects) {
    if (!projectsList) return;
    if (!projects.length) {
      projectsList.innerHTML = `<p class="admin-empty">No projects saved yet.</p>`;
      return;
    }
    projectsList.innerHTML = projects
      .map(
        (p) => `
      <div class="admin-item-row">
        <div>
          <span class="mono-tag">${escapeHtml(p.categoryLabel)} · ${escapeHtml(p.year)}</span>
          <h3>${escapeHtml(p.title)}</h3>
          <p>${escapeHtml(p.summary)}</p>
        </div>
        <button type="button" class="btn btn-secondary btn-sm" data-delete-project="${escapeHtml(p.id)}">Delete</button>
      </div>`
      )
      .join("");
  }

  function renderAdminSkills(skills) {
    if (!skillsList) return;
    if (!skills.length) {
      skillsList.innerHTML = `<p class="admin-empty">No skill cards saved yet.</p>`;
      return;
    }
    skillsList.innerHTML = skills
      .map(
        (s) => `
      <div class="admin-item-row">
        <div>
          <span class="mono-tag">${escapeHtml(s.groupTag)}</span>
          <h3>${escapeHtml(s.title)}</h3>
          <p>${escapeHtml((s.items || []).join(" · "))}</p>
        </div>
        <button type="button" class="btn btn-secondary btn-sm" data-delete-skill="${escapeHtml(s.id)}">Delete</button>
      </div>`
      )
      .join("");
  }

  function renderAdminEducation(education) {
    if (!educationList) return;
    if (!education.length) {
      educationList.innerHTML = `<p class="admin-empty">No education entries saved yet.</p>`;
      return;
    }
    educationList.innerHTML = education
      .map(
        (e) => `
      <div class="admin-item-row">
        <div>
          <span class="mono-tag">${escapeHtml(e.period)} · ${escapeHtml(e.location)}</span>
          <h3>${escapeHtml(e.degree)} — ${escapeHtml(e.institution)}</h3>
          ${e.description ? `<p>${escapeHtml(e.description)}</p>` : ""}
        </div>
        <button type="button" class="btn btn-secondary btn-sm" data-delete-edu="${escapeHtml(e.id)}">Delete</button>
      </div>`
      )
      .join("");
  }

  function renderAdminMessages(messages) {
    if (!messagesList) return;
    if (!messages.length) {
      messagesList.innerHTML = `<p class="admin-empty">No contact messages yet.</p>`;
      return;
    }
    messagesList.innerHTML = messages
      .map(
        (m) => `
      <div class="admin-item-row">
        <div>
          <span class="mono-tag">#${escapeHtml(m.id)} · ${escapeHtml(m.created_at)}</span>
          <h3>${escapeHtml(m.name)} (${escapeHtml(m.email)})</h3>
          <p>${escapeHtml(m.message)}</p>
        </div>
        <button type="button" class="btn btn-secondary btn-sm" data-delete-msg="${escapeHtml(m.id)}">Delete</button>
      </div>`
      )
      .join("");
  }

  async function loadAllData() {
    try {
      const portfolio = await apiRequest("/api/portfolio");
      populateProfileForm(portfolio.profile);
      renderAdminProjects(portfolio.projects || []);
      renderAdminSkills(portfolio.skills || []);
      renderAdminEducation(portfolio.education || []);
    } catch (err) {
      showToast(err.message);
    }
    loadMessages();
  }

  async function loadMessages() {
    try {
      const data = await apiRequest("/api/messages");
      renderAdminMessages(data.messages || []);
    } catch {
      if (messagesList) {
        messagesList.innerHTML = `<p class="admin-empty">Run with <code>python app.py</code> to load messages.</p>`;
      }
    }
  }

  if (profileForm) {
    profileForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const payload = Object.fromEntries(new FormData(profileForm).entries());
      setStatus(profileStatus, "Saving profile...");
      try {
        await apiRequest("/api/profile", {
          method: "PUT",
          body: JSON.stringify(payload)
        });
        setStatus(profileStatus, "Profile saved to portfolio.db!", "is-success");
        showToast("Profile updated");
      } catch (err) {
        setStatus(profileStatus, err.message, "is-error");
      }
    });
  }

  if (projectForm) {
    projectForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const raw = Object.fromEntries(new FormData(projectForm).entries());
      setStatus(projectStatus, "Adding project...");
      try {
        await apiRequest("/api/projects", {
          method: "POST",
          body: JSON.stringify(raw)
        });
        projectForm.reset();
        setStatus(projectStatus, "Project added to SQLite!", "is-success");
        showToast("Project added");
        await loadAllData();
      } catch (err) {
        setStatus(projectStatus, err.message, "is-error");
      }
    });
  }

  if (skillForm) {
    skillForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const raw = Object.fromEntries(new FormData(skillForm).entries());
      setStatus(skillStatus, "Adding skill card...");
      try {
        await apiRequest("/api/skills", {
          method: "POST",
          body: JSON.stringify(raw)
        });
        skillForm.reset();
        setStatus(skillStatus, "Skill card added!", "is-success");
        showToast("Skill card added");
        await loadAllData();
      } catch (err) {
        setStatus(skillStatus, err.message, "is-error");
      }
    });
  }

  if (educationForm) {
    educationForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const raw = Object.fromEntries(new FormData(educationForm).entries());
      setStatus(educationStatus, "Adding education...");
      try {
        await apiRequest("/api/education", {
          method: "POST",
          body: JSON.stringify(raw)
        });
        educationForm.reset();
        setStatus(educationStatus, "Education entry added!", "is-success");
        showToast("Education added");
        await loadAllData();
      } catch (err) {
        setStatus(educationStatus, err.message, "is-error");
      }
    });
  }

  document.addEventListener("click", async (event) => {
    const projSlug = event.target.closest("[data-delete-project]")?.dataset.deleteProject;
    const skillId = event.target.closest("[data-delete-skill]")?.dataset.deleteSkill;
    const eduId = event.target.closest("[data-delete-edu]")?.dataset.deleteEdu;
    const msgId = event.target.closest("[data-delete-msg]")?.dataset.deleteMsg;

    try {
      if (projSlug) {
        await apiRequest(`/api/projects/${encodeURIComponent(projSlug)}`, { method: "DELETE" });
        showToast("Project deleted");
        await loadAllData();
      } else if (skillId) {
        await apiRequest(`/api/skills/${encodeURIComponent(skillId)}`, { method: "DELETE" });
        showToast("Skill card deleted");
        await loadAllData();
      } else if (eduId) {
        await apiRequest(`/api/education/${encodeURIComponent(eduId)}`, { method: "DELETE" });
        showToast("Education entry deleted");
        await loadAllData();
      } else if (msgId) {
        await apiRequest(`/api/messages/${encodeURIComponent(msgId)}`, { method: "DELETE" });
        showToast("Message deleted");
        await loadMessages();
      }
    } catch (err) {
      showToast(err.message);
    }
  });

  if (refreshMessagesBtn) {
    refreshMessagesBtn.addEventListener("click", loadMessages);
  }

  loadAllData();
});
