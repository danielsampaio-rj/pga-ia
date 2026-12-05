const workspace = document.getElementById("workspace");
const rightSidebar = document.getElementById("sidebar");
const leftSidebar = document.getElementById("left-sidebar");
const rightToggle = document.getElementById("right-sidebar-toggle");
const leftToggle = document.getElementById("left-sidebar-toggle");
const queueButton = document.getElementById("email-queue-button");
const overviewButton = document.getElementById("overview-button");
const queueCard = document.getElementById("email-queue-card");
const emailGrid = document.getElementById("email-grid");
const queueSummary = document.getElementById("queue-summary");
const queueRefresh = document.getElementById("queue-refresh");

function formatValue(value) {
  if (value === null || value === undefined || value === "") return "—";
  if (typeof value === "object") return JSON.stringify(value);
  return String(value);
}

function renderEmails(emails) {
  emailGrid.replaceChildren();
  queueSummary.textContent = `${emails.length} e-mail${emails.length === 1 ? "" : "s"} na fila`;

  if (!emails.length) {
    const empty = document.createElement("p");
    empty.className = "queue-message";
    empty.textContent = "Nenhum e-mail encontrado na fila.";
    emailGrid.append(empty);
    return;
  }

  for (const email of emails) {
    const card = document.createElement("article");
    const status = formatValue(email.status_processamento).trim().toLocaleLowerCase("pt-BR");
    card.className = "email-card";
    card.dataset.status = status;

    const dot = document.createElement("span");
    dot.className = "email-status-dot";
    dot.setAttribute("aria-hidden", "true");
    card.append(dot);

    const title = document.createElement("h3");
    title.className = "email-card-title";
    title.textContent = email.email_assunto || "E-mail sem assunto";
    card.append(title);

    const metadata = document.createElement("div");
    metadata.className = "email-card-meta";
    for (const [key, value] of Object.entries(email)) {
      const item = document.createElement("span");
      const label = document.createElement("strong");
      label.textContent = `${key.replaceAll("_", " ")}: `;
      item.append(label, document.createTextNode(formatValue(value)));
      metadata.append(item);
    }
    card.append(metadata);
    emailGrid.append(card);
  }
}

async function loadEmails() {
  queueSummary.textContent = "Carregando e-mails…";
  queueRefresh.disabled = true;
  try {
    const response = await fetch("/emails", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error(`Falha ao carregar a fila (HTTP ${response.status}).`);
    const emails = await response.json();
    if (!Array.isArray(emails)) throw new Error("A resposta da API não contém uma lista de e-mails.");
    renderEmails(emails);
  } catch (error) {
    emailGrid.replaceChildren();
    queueSummary.textContent = "Não foi possível carregar a fila.";
    const message = document.createElement("p");
    message.className = "queue-message";
    message.textContent = error.message || "Verifique a conexão com a API e tente novamente.";
    emailGrid.append(message);
  } finally {
    queueRefresh.disabled = false;
  }
}

function setSidebarOpen(side, isOpen) {
  const sidebar = side === "left" ? leftSidebar : rightSidebar;
  const toggle = side === "left" ? leftToggle : rightToggle;
  workspace.dataset[`${side}Sidebar`] = isOpen ? "open" : "closed";
  sidebar.setAttribute("aria-hidden", String(!isOpen));
  toggle.setAttribute("aria-expanded", String(isOpen));
  toggle.setAttribute("aria-label", `${isOpen ? "Fechar" : "Abrir"} ${side === "left" ? "navegação" : "painel lateral"}`);
  if (side === "right") toggle.querySelector("span").textContent = isOpen ? ">>>" : "<<<";
}

rightToggle.addEventListener("click", () => setSidebarOpen("right", workspace.dataset.rightSidebar !== "open"));
leftToggle.addEventListener("click", () => setSidebarOpen("left", workspace.dataset.leftSidebar !== "open"));

queueButton.addEventListener("click", () => {
  queueCard.hidden = false;
  queueButton.setAttribute("aria-pressed", "true");
  overviewButton.setAttribute("aria-pressed", "false");
  workspace.dataset.module = "email-queue";
  loadEmails();
});

queueRefresh.addEventListener("click", loadEmails);

overviewButton.addEventListener("click", () => {
  queueCard.hidden = true;
  queueButton.setAttribute("aria-pressed", "false");
  overviewButton.setAttribute("aria-pressed", "true");
  workspace.dataset.module = "home";
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    queueCard.hidden = true;
    queueButton.setAttribute("aria-pressed", "false");
    overviewButton.setAttribute("aria-pressed", "true");
    workspace.dataset.module = "home";
    if (workspace.dataset.rightSidebar === "open") setSidebarOpen("right", false);
    if (workspace.dataset.leftSidebar === "open") setSidebarOpen("left", false);
  }
});
