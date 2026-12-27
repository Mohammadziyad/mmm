const alertArea = document.getElementById("alert-area");
const tbody = document.getElementById("issues-tbody");
const form = document.getElementById("issue-form");
const detailCard = document.getElementById("detail-card");

let allIssues = [];

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function showAlert(message, type = "info") {
  if (!alertArea) return;
  alertArea.innerHTML = `
    <div class="alert alert-${type}" role="alert">
      ${escapeHtml(message)}
    </div>`;
}

async function apiRequest(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  if (res.status === 204) return null;

  let payload = null;
  try {
    payload = await res.json();
  } catch (_) {}

  if (!res.ok) {
    const detail = Array.isArray(payload?.detail)
      ? payload.detail.map((d) => d.msg).join(", ")
      : payload?.detail || `HTTP ${res.status}`;
    throw new Error(detail);
  }
  return payload;
}

function renderRows(items) {
  if (!tbody) return;
  if (!items.length) {
    tbody.innerHTML = `<tr><td colspan="5" class="text-center text-muted">No matching issues found.</td></tr>`;
    return;
  }
  tbody.innerHTML = items.map((item) => `
    <tr>
      <td>${item.id}</td>
      <td><a href="/issues/ui/${item.id}">${escapeHtml(item.title)}</a></td>
      <td>${escapeHtml(item.priority)}</td>
      <td>
        <select class="form-select form-select-sm status-select" data-id="${item.id}" aria-label="Change status">
          <option value="OPEN" ${item.status === "OPEN" ? "selected" : ""}>OPEN</option>
          <option value="IN_PROGRESS" ${item.status === "IN_PROGRESS" ? "selected" : ""}>IN_PROGRESS</option>
          <option value="CLOSED" ${item.status === "CLOSED" ? "selected" : ""}>CLOSED</option>
        </select>
      </td>
      <td class="d-flex gap-1">
        <button type="button" class="btn btn-sm btn-outline-primary edit-btn" data-id="${item.id}">Edit</button>
        <button type="button" class="btn btn-sm btn-outline-danger delete-btn" data-id="${item.id}">Delete</button>
      </td>
    </tr>`).join("");
}

function applyFilters() {
  const q = (document.getElementById("search-input")?.value || "").trim().toLowerCase();
  const status = document.getElementById("status-filter")?.value || "";
  const filtered = allIssues.filter((item) => {
    const matchesTitle = !q || String(item.title).toLowerCase().includes(q);
    const matchesStatus = !status || item.status === status;
    return matchesTitle && matchesStatus;
  });
  renderRows(filtered);
}

async function loadIssues() {
  try {
    allIssues = await apiRequest("/issues");
    applyFilters();
  } catch (err) {
    showAlert(`Failed to load issues: ${err.message}`, "danger");
    if (tbody) {
      tbody.innerHTML = `<tr><td colspan="5" class="text-center text-danger">Error loading data.</td></tr>`;
    }
  }
}

function resetForm() {
  if (!form) return;
  form.reset();
  document.getElementById("issue-id").value = "";
  document.getElementById("form-title").textContent = "Create Issue";
}

if (form) {
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const id = document.getElementById("issue-id").value;
    const body = {
      title: document.getElementById("title").value.trim(),
      priority: document.getElementById("priority").value,
      status: document.getElementById("status").value,
    };
    try {
      if (id) {
        await apiRequest(`/issues/${id}`, { method: "PATCH", body: JSON.stringify(body) });
        showAlert(`Issue #${id} updated successfully.`, "success");
      } else {
        const created = await apiRequest("/issues", { method: "POST", body: JSON.stringify(body) });
        showAlert(`Issue #${created.id} created successfully.`, "success");
      }
      resetForm();
      await loadIssues();
    } catch (err) {
      showAlert(`Validation or server error: ${err.message}`, "danger");
    }
  });

  document.getElementById("clear-btn")?.addEventListener("click", resetForm);
  document.getElementById("search-input")?.addEventListener("input", applyFilters);
  document.getElementById("status-filter")?.addEventListener("change", applyFilters);
  document.getElementById("reset-filters-btn")?.addEventListener("click", () => {
    document.getElementById("search-input").value = "";
    document.getElementById("status-filter").value = "";
    applyFilters();
  });

  tbody?.addEventListener("change", async (e) => {
    const sel = e.target.closest(".status-select");
    if (!sel) return;
    const id = sel.dataset.id;
    try {
      await apiRequest(`/issues/${id}`, { method: "PATCH", body: JSON.stringify({ status: sel.value }) });
      showAlert(`Issue #${id} status changed to ${sel.value}.`, "success");
      await loadIssues();
    } catch (err) {
      showAlert(`Status update failed: ${err.message}`, "danger");
      await loadIssues();
    }
  });

  tbody?.addEventListener("click", async (e) => {
    const id = e.target.dataset.id;
    if (!id) return;
    if (e.target.classList.contains("edit-btn")) {
      const item = allIssues.find((x) => String(x.id) === String(id));
      if (!item) return;
      document.getElementById("issue-id").value = item.id;
      document.getElementById("title").value = item.title;
      document.getElementById("priority").value = item.priority;
      document.getElementById("status").value = item.status;
      document.getElementById("form-title").textContent = `Edit Issue #${item.id}`;
    } else if (e.target.classList.contains("delete-btn")) {
      try {
        await apiRequest(`/issues/${id}`, { method: "DELETE" });
        showAlert(`Issue #${id} deleted.`, "warning");
        await loadIssues();
      } catch (err) {
        showAlert(`Delete failed: ${err.message}`, "danger");
      }
    }
  });

  loadIssues();
}

if (detailCard) {
  const id = detailCard.dataset.issueId;
  apiRequest(`/issues/${id}`)
    .then((item) => {
      document.getElementById("detail-content").innerHTML = `
        <h1 class="h4">${escapeHtml(item.title)}</h1>
        <p><strong>ID:</strong> ${item.id}</p>
        <p><strong>Priority:</strong> ${escapeHtml(item.priority)}</p>
        <p><strong>Status:</strong> ${escapeHtml(item.status)}</p>
        <p><strong>AI State:</strong> ${escapeHtml(item.ai_state || "-")}</p>`;
    })
    .catch((err) => {
      document.getElementById("detail-content").innerHTML =
        `<div class="alert alert-danger">${escapeHtml(err.message)}</div>`;
    });
}