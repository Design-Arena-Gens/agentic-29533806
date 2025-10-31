"use client";

import { useMemo, useState } from "react";
import type { ReactNode } from "react";
import type { BusinessModel, BusinessExample } from "@/data/businessModels";

type ViewMode = "grid" | "list";

interface BusinessExplorerProps {
  models: BusinessModel[];
}

interface ExampleCardProps {
  example: BusinessExample;
  modelCategory: string;
  index: number;
}

function highlightMatch(text: string, query: string): ReactNode {
  if (!query) {
    return text;
  }

  const regex = new RegExp(`(${query.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&")})`, "ig");
  const parts = text.split(regex);
  return parts.map((part, idx) =>
    idx % 2 === 1 ? (
      <mark key={`${part}-${idx}`} className="highlight">
        {part}
      </mark>
    ) : (
      <span key={`${part}-${idx}`}>{part}</span>
    )
  );
}

function ExampleCard({ example, modelCategory, index }: ExampleCardProps) {
  return (
    <article className="example-card" aria-labelledby={`example-${modelCategory}-${index}`}>
      <header className="example-header">
        <p className="example-index" aria-hidden="true">
          {index + 1}
        </p>
        <div>
          <h3 id={`example-${modelCategory}-${index}`}>{example.title}</h3>
          <p className="example-summary">{example.summary}</p>
        </div>
      </header>
      <dl className="example-meta">
        <div>
          <dt>Target Users</dt>
          <dd>{example.targetUsers}</dd>
        </div>
        <div>
          <dt>UI &amp; UX Considerations</dt>
          <dd>
            <ul>
              {example.uiConsiderations.map((item) => (
                <li key={item.label}>
                  <span className="label">{item.label}:</span> {item.details}
                </li>
              ))}
            </ul>
          </dd>
        </div>
        <div>
          <dt>Key Interactive Elements</dt>
          <dd>
            <ul>
              {example.keyInteractions.map((item) => (
                <li key={item.label}>
                  <span className="label">{item.label}:</span> {item.description}
                </li>
              ))}
            </ul>
          </dd>
        </div>
        <div>
          <dt>Primary User Flows</dt>
          <dd>
            <ul>
              {example.primaryFlows.map((flow) => (
                <li key={flow.name}>
                  <span className="label">{flow.name}:</span>{" "}
                  <span>{flow.steps.join(" → ")}</span>
                </li>
              ))}
            </ul>
          </dd>
        </div>
      </dl>
    </article>
  );
}

export function BusinessExplorer({ models }: BusinessExplorerProps) {
  const [searchTerm, setSearchTerm] = useState("");
  const [viewMode, setViewMode] = useState<ViewMode>("grid");

  const normalizedQuery = searchTerm.trim().toLowerCase();

  const filteredModels = useMemo(() => {
    if (!normalizedQuery) {
      return models;
    }

    return models
      .map((model) => {
        const examples = model.examples.filter((example) => {
          const haystack = [
            model.category,
            example.title,
            example.summary,
            example.targetUsers,
            ...example.uiConsiderations.map((item) => `${item.label} ${item.details}`),
            ...example.keyInteractions.map((item) => `${item.label} ${item.description}`),
            ...example.primaryFlows.map((flow) => `${flow.name} ${flow.steps.join(" ")}`)
          ]
            .join(" ")
            .toLowerCase();

          return haystack.includes(normalizedQuery);
        });

        return {
          ...model,
          examples
        };
      })
      .filter((model) => model.examples.length > 0);
  }, [models, normalizedQuery]);

  return (
    <section aria-label="Business model explorer" className="explorer">
      <div className="toolbar" role="search">
        <label htmlFor="search" className="sr-only">
          Search examples
        </label>
        <input
          id="search"
          type="search"
          placeholder="Search by category, example, interaction, or flow..."
          value={searchTerm}
          onChange={(event) => setSearchTerm(event.target.value)}
          aria-describedby="search-hint"
        />
        <p id="search-hint" className="search-hint">
          Results update as you type. Use keywords like “WCAG”, “micro-interactions”, or “checkout”.
        </p>
        <div className="view-mode" role="group" aria-label="Select layout">
          <button
            type="button"
            className={viewMode === "grid" ? "active" : ""}
            aria-pressed={viewMode === "grid"}
            onClick={() => setViewMode("grid")}
          >
            Grid view
          </button>
          <button
            type="button"
            className={viewMode === "list" ? "active" : ""}
            aria-pressed={viewMode === "list"}
            onClick={() => setViewMode("list")}
          >
            List view
          </button>
        </div>
      </div>

      {normalizedQuery && filteredModels.length === 0 ? (
        <p role="status" className="empty-state">
          No matches found. Try different keywords or clear the search.
        </p>
      ) : (
        filteredModels.map((model) => (
          <section key={model.category} className="model-section" aria-labelledby={model.category}>
            <div className="model-header">
              <h2 id={model.category}>{model.category}</h2>
              <p>{model.valueProposition}</p>
              <ul className="monetization">
                {model.monetizationNotes.map((note) => (
                  <li key={note}>{highlightMatch(note, normalizedQuery)}</li>
                ))}
              </ul>
            </div>
            <div
              className={`examples ${viewMode}`}
              role="list"
              aria-label={`${model.category} examples`}
            >
              {model.examples.map((example, index) => (
                <div key={example.title} role="listitem">
                  <ExampleCard example={example} modelCategory={model.category} index={index} />
                </div>
              ))}
            </div>
          </section>
        ))
      )}
    </section>
  );
}

export default BusinessExplorer;
