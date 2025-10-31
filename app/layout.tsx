import "@/app/globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Browser-Optimized Online Business Models",
  description:
    "Comprehensive catalog of browser-first online business types with UX considerations, responsive behavior, and accessible interaction patterns."
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="theme-light">
        <a className="skip-link" href="#main-content">
          Skip to main content
        </a>
        <header className="app-header">
          <div className="container">
            <p className="eyebrow">Web Business Blueprint</p>
            <h1>Browser-Optimized Online Business Models</h1>
            <p className="intro">
              Explore an exhaustive catalog of digital business opportunities designed for modern browsers.
              Each entry highlights responsive UX, accessibility, performance, and interaction patterns.
            </p>
          </div>
        </header>
        <main id="main-content" className="container">
          {children}
        </main>
        <footer className="app-footer">
          <div className="container">
            <p>Crafted for rapid ideation and launch-ready browser experiences.</p>
          </div>
        </footer>
      </body>
    </html>
  );
}
