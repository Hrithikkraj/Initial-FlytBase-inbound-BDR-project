import { useState } from "react";
import axios from "axios";
import "./App.css";

const prettyLabel = (key) =>
  key
    .replace(/_/g, " ")
    .replace(/\b\w/g, (char) => char.toUpperCase());

function ResultCard({ title, children, tone }) {
  return (
    <div className={`card ${tone ? `card-${tone}` : ""}`}>
      <div className="card-title">
        <h3>{title}</h3>
      </div>
      {children}
    </div>
  );
}

function renderValue(value) {
  if (value == null) return <span className="muted">Not provided</span>;

  if (Array.isArray(value)) {
    if (!value.length) return <span className="muted">None</span>;

    return (
      <ul className="list-pill">
        {value.map((item, index) => (
          <li key={index}>{typeof item === "object" ? JSON.stringify(item) : item}</li>
        ))}
      </ul>
    );
  }

  if (typeof value === "object") {
    return (
      <dl className="detail-grid">
        {Object.entries(value).map(([key, item]) => (
          <div className="detail-row" key={key}>
            <dt>{prettyLabel(key)}</dt>
            <dd>{renderValue(item)}</dd>
          </div>
        ))}
      </dl>
    );
  }

  return <p className="value-text">{String(value)}</p>;
}

function App() {
  const [email, setEmail] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const runWorkflow = async () => {
    setLoading(true);
    setResult(null);

    try {
      const response = await axios.post("http://127.0.0.1:8001/run", {
        email: email,
      });

      setResult(response.data);
    } catch (err) {
      alert("Backend Error");
      console.log(err);
    }

    setLoading(false);
  };

  return (
    <div className="app-shell">
      <div className="hero">
        <p className="eyebrow">FlytBase AI SDR Assistant</p>
        <h1>Turn a raw lead email into a polished sales workflow.</h1>
        <p className="hero-copy">
          Paste an incoming email and generate a structured view of the lead,
          qualification, research, personalization, and draft response.
        </p>
      </div>

      <div className="layout">
        <section className="panel input-panel">
          <div className="panel-header">
            <h2>Lead email</h2>
            <span>Input</span>
          </div>

          <textarea
            className="email-input"
            placeholder="Paste incoming lead email..."
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <div className="actions">
            <button onClick={runWorkflow} disabled={loading || !email.trim()}>
              {loading ? "Generating..." : "Generate Intelligence"}
            </button>
            <p className="helper-text">
              The backend response will appear as structured cards on the right.
            </p>
          </div>
        </section>

        <section className="results-column">
          {loading && (
            <div className="panel status-panel">
              <div className="spinner" />
              <div>
                <h2>Processing lead</h2>
                <p>Building intelligence and drafting the outreach flow.</p>
              </div>
            </div>
          )}

          {result ? (
            <div className="results-grid">
              <ResultCard title="Lead" tone="violet">
                {renderValue(result.lead)}
              </ResultCard>

              <ResultCard title="Qualification" tone="blue">
                {result.qualification ? (
                  <div className="qualification-hero">
                    <div className="score-badge">
                      <span>Score</span>
                      <strong>{result.qualification.score ?? "—"}</strong>
                    </div>
                    <div className="score-badge">
                      <span>Tier</span>
                      <strong>{result.qualification.tier ?? "—"}</strong>
                    </div>
                  </div>
                ) : null}
                {renderValue(result.qualification?.reasons ?? result.qualification)}
              </ResultCard>

              <ResultCard title="Research" tone="mint">
                {renderValue(result.research)}
              </ResultCard>

              <ResultCard title="Personalization" tone="rose">
                {renderValue(result.personalization)}
              </ResultCard>

              <ResultCard title="Email" tone="gold">
                {typeof result.email === "string" ? (
                  <blockquote className="email-blockquote">{result.email}</blockquote>
                ) : (
                  renderValue(result.email)
                )}
              </ResultCard>
            </div>
          ) : (
            !loading && (
              <div className="panel empty-state">
                <h2>No workflow generated yet</h2>
                <p>
                  Add an email on the left to preview the assistant output in a
                  clean, readable layout.
                </p>
              </div>
            )
          )}
        </section>
      </div>
    </div>
  );
}

export default App;