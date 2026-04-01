import { Link } from 'react-router-dom';
import { useDocumentTitle } from '../hooks/useDocumentTitle';

export default function LandingPage() {
  useDocumentTitle('Home');

  return (
    <div className="landing">
      <section className="hero card">
        <div className="hero__content">
          <span className="eyebrow">Production-ready frontend</span>
          <h1>Monitor Nextflow pipelines with clarity, speed, and live updates.</h1>
          <p>
            Track pipelines, inspect runs, review tasks, process stats, artifacts, and events from a
            clean deployment-ready interface built with React, Vite, and TypeScript.
          </p>
          <div className="hero__actions">
            <Link to="/dashboard" className="button button--primary">
              Open Dashboard
            </Link>
            <a href="#features" className="button button--secondary">
              Explore Features
            </a>
          </div>
        </div>
        <div className="hero__panel">
          <div className="hero-metric">
            <strong>Real-time polling</strong>
            <span>Every 3 to 5 seconds</span>
          </div>
          <div className="hero-metric">
            <strong>Multi-pipeline view</strong>
            <span>Runs across the environment</span>
          </div>
          <div className="hero-metric">
            <strong>Deployment-ready</strong>
            <span>Docker + Nginx included</span>
          </div>
        </div>
      </section>

      <section id="features" className="feature-grid">
        <article className="card feature-card">
          <h2>Dashboard-first workflow</h2>
          <p>See pipelines, all runs, and active runs in one place without hopping between tools.</p>
        </article>
        <article className="card feature-card">
          <h2>Deep run visibility</h2>
          <p>Inspect tasks, process-level summaries, artifacts, and event history for every run.</p>
        </article>
        <article className="card feature-card">
          <h2>Built for production</h2>
          <p>Responsive layout, route-based navigation, typed API layer, and minimal dependencies.</p>
        </article>
      </section>
    </div>
  );
}
