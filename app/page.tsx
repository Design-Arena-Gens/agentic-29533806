import { BusinessExplorer } from "@/components/BusinessExplorer";
import { businessModels } from "@/data/businessModels";

export default function Page() {
  return (
    <div className="page-content">
      <aside className="page-intro">
        <h2>How to use this library</h2>
        <p>
          Browse by business model, explore responsive UI and accessibility guidance, and study the
          primary user flows that make each example successful. Use the search to jump directly to
          specific interactions such as licensing, onboarding, or checkout experiences.
        </p>
        <ul>
          <li>All examples prioritize responsive layouts, fast loading, and WCAG-compliant design.</li>
          <li>Key interactive elements highlight modern patterns like micro-interactions and animations.</li>
          <li>User flows capture the critical steps to map when building your own implementation.</li>
        </ul>
      </aside>
      <BusinessExplorer models={businessModels} />
    </div>
  );
}
