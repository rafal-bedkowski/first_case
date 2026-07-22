const categorySelect = document.getElementById("category");
const newCaseBtn = document.getElementById("new-case-btn");
const caseArea = document.getElementById("case-area");
const emptyState = document.getElementById("empty-state");
const categoryBadge = document.getElementById("case-category-badge");
const casePrompt = document.getElementById("case-prompt");
const frameworkSteps = document.getElementById("framework-steps");

const CATEGORY_LABELS = {
  consumer: "Consumer",
  b2b: "B2B",
  ai_llm: "AI / LLM",
  growth: "Growth",
};

async function logEvent(eventType, extra = {}) {
  try {
    await fetch("/api/event", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ event_type: eventType, ...extra }),
    });
  } catch (err) {
    // Don't let analytics failures break the UI.
    console.warn("event log failed", err);
  }
}

function renderFramework(currentCase) {
  frameworkSteps.innerHTML = "";
  window.FRAMEWORK.steps.forEach((step, i) => {
    const li = document.createElement("li");
    const hint = currentCase.hints?.[i] ?? "";
    li.innerHTML = `<strong>${step.title}</strong>${step.generic} <span class="hint">${hint}</span>`;
    frameworkSteps.appendChild(li);
  });
}

async function fetchCase() {
  const category = categorySelect.value;
  const url = category
    ? `/api/case/random?category=${encodeURIComponent(category)}`
    : "/api/case/random";

  newCaseBtn.disabled = true;
  newCaseBtn.textContent = "Loading...";

  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`request failed: ${res.status}`);
    const currentCase = await res.json();

    categoryBadge.textContent = CATEGORY_LABELS[currentCase.category] ?? currentCase.category;
    casePrompt.textContent = currentCase.prompt_text;
    renderFramework(currentCase);

    caseArea.classList.remove("hidden");
    emptyState.classList.add("hidden");

    logEvent("new_case_click", { case_id: currentCase.id, category: currentCase.category });
  } catch (err) {
    console.error(err);
    casePrompt.textContent = "Couldn't load a case right now — try again in a moment.";
    caseArea.classList.remove("hidden");
    emptyState.classList.add("hidden");
  } finally {
    newCaseBtn.disabled = false;
    newCaseBtn.textContent = "Give me a case";
  }
}

newCaseBtn.addEventListener("click", fetchCase);
categorySelect.addEventListener("change", () => {
  logEvent("category_filter", { category: categorySelect.value || null });
});
