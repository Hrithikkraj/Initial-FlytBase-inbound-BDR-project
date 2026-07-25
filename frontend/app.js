const apiUrlInput = document.querySelector("#apiUrl");
const apiStatus = document.querySelector("#apiStatus");
const statusDot = document.querySelector(".status-dot");
const emailInput = document.querySelector("#emailInput");
const runBtn = document.querySelector("#runBtn");
const clearBtn = document.querySelector("#clearBtn");
const sampleBtn = document.querySelector("#sampleBtn");
const message = document.querySelector("#message");
const results = document.querySelector("#results");

const leadGrid = document.querySelector("#leadGrid");
const scoreValue = document.querySelector("#scoreValue");
const tierBadge = document.querySelector("#tierBadge");
const qualificationReasons = document.querySelector("#qualificationReasons");
const researchContent = document.querySelector("#researchContent");
const personalizationContent = document.querySelector("#personalizationContent");
const emailSubject = document.querySelector("#emailSubject");
const emailBody = document.querySelector("#emailBody");

const sampleEmail = `Hi FlytBase team,

I am Rodrigo Castillo, Head of Operations at SQM in Chile. We are evaluating autonomous drone inspection for our mining sites and want to understand deployment options for Q3. Anglo American mentioned your team.

Can you share how FlytBase supports remote operations across multiple industrial sites?

Regards,
Rodrigo`;

sampleBtn.addEventListener("click", () => {
  emailInput.value = sampleEmail;
  emailInput.focus();
});

clearBtn.addEventListener("click", () => {
  emailInput.value = "";
  results.hidden = true;
  hideMessage();
  setStatus("Ready");
});

runBtn.addEventListener("click", runAnalysis);

async function runAnalysis() {
  const email = emailInput.value.trim();
  const apiUrl = apiUrlInput.value.trim();

  if (!email) {
    showMessage("Add a lead email before running the workflow.", true);
    emailInput.focus();
    return;
  }

  if (!apiUrl) {
    showMessage("Add the backend endpoint URL.", true);
    apiUrlInput.focus();
    return;
  }

  setLoading(true);
  hideMessage();

  try {
    const response = await fetch(apiUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ email }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "The backend returned an error.");
    }

    renderResults(data);
    setStatus("Complete");
  } catch (error) {
    results.hidden = true;
    setStatus("Error", "error");
    showMessage(error.message || "Something went wrong.", true);
  } finally {
    setLoading(false);
  }
}

function renderResults(data) {
  renderLead(data.lead || {});
  renderQualification(data.qualification || {});
  renderObject(researchContent, data.research || {});
  renderObject(personalizationContent, data.personalization || {});
  renderEmail(data.email || {});
  results.hidden = false;
  results.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderLead(lead) {
  leadGrid.innerHTML = "";
  const entries = Object.entries(lead);

  if (!entries.length) {
    leadGrid.appendChild(emptyBlock("No lead details returned"));
    return;
  }

  entries.forEach(([key, value]) => {
    const item = document.createElement("div");
    item.className = "detail";
    const label = document.createElement("span");
    const detail = document.createElement("strong");
    label.textContent = formatLabel(key);
    detail.textContent = formatValue(value);
    item.append(label, detail);
    leadGrid.appendChild(item);
  });
}

function renderQualification(qualification) {
  const score = Number(qualification.score ?? 0);
  const tier = qualification.tier || qualification.priority || "--";
  const reasons =
    qualification.reasons ||
    qualification.known_information ||
    qualification.missing_information ||
    [];

  scoreValue.textContent = Number.isFinite(score) ? score : "--";
  document.documentElement.style.setProperty("--score", `${Math.min(score, 100)}%`);
  tierBadge.textContent = `Tier ${tier}`;
  qualificationReasons.innerHTML = "";

  if (!reasons.length && qualification.reasoning) {
    reasons.push(qualification.reasoning);
  }

  if (!reasons.length) {
    qualificationReasons.appendChild(listItem("No qualification reasons returned"));
    return;
  }

  reasons.forEach((reason) => qualificationReasons.appendChild(listItem(reason)));
}

function renderObject(container, value) {
  container.innerHTML = "";

  if (!value || !Object.keys(value).length) {
    container.appendChild(contentBlock("Details", "No data returned"));
    return;
  }

  Object.entries(value).forEach(([key, entry]) => {
    container.appendChild(contentBlock(formatLabel(key), formatValue(entry)));
  });
}

function renderEmail(email) {
  emailSubject.textContent = email.subject || "No subject returned";
  emailBody.textContent = email.email || email.body || "No email body returned";
}

function contentBlock(label, value) {
  const block = document.createElement("div");
  block.className = "content-block";
  const title = document.createElement("span");
  const text = document.createElement("p");
  title.textContent = label;
  text.textContent = formatValue(value);
  block.append(title, text);
  return block;
}

function emptyBlock(text) {
  const block = document.createElement("div");
  block.className = "detail";
  const detail = document.createElement("strong");
  detail.textContent = text;
  block.appendChild(detail);
  return block;
}

function listItem(text) {
  const item = document.createElement("li");
  item.textContent = formatValue(text);
  return item;
}

function formatLabel(key) {
  return key.replace(/_/g, " ").replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function formatValue(value) {
  if (value === null || value === undefined || value === "") {
    return "Not available";
  }

  if (Array.isArray(value)) {
    return value.length ? value.map(formatValue).join(", ") : "None";
  }

  if (typeof value === "object") {
    return JSON.stringify(value, null, 2);
  }

  return String(value);
}

function showMessage(text, isError = false) {
  message.textContent = text;
  message.classList.toggle("error", isError);
  message.hidden = false;
}

function hideMessage() {
  message.hidden = true;
  message.textContent = "";
  message.classList.remove("error");
}

function setLoading(isLoading) {
  runBtn.disabled = isLoading;
  runBtn.textContent = isLoading ? "Running..." : "Run analysis";
  if (isLoading) {
    setStatus("Running", "loading");
  }
}

function setStatus(text, state = "") {
  apiStatus.textContent = text;
  statusDot.className = `status-dot ${state}`.trim();
}


