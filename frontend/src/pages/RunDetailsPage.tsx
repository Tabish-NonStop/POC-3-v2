import { Link, useParams } from 'react-router-dom';
import PageHeader from '../components/PageHeader';
import SectionCard from '../components/SectionCard';
import StatCard from '../components/StatCard';
import LoadingState from '../components/LoadingState';
import ErrorState from '../components/ErrorState';
import EmptyState from '../components/EmptyState';
import StatusBadge from '../components/StatusBadge';
import TasksTable from '../components/tables/TasksTable';
import ProcessStatsTable from '../components/tables/ProcessStatsTable';
import EventsTable from '../components/tables/EventsTable';
import ArtifactsTable from '../components/tables/ArtifactsTable';
import { getRunDetails } from '../api/dashboard';
import { usePollingQuery } from '../hooks/usePollingQuery';
import { useDocumentTitle } from '../hooks/useDocumentTitle';

export default function RunDetailsPage() {
  const { runId = '' } = useParams();
  useDocumentTitle(`Run ${runId}`);

  const runDetailsQuery = usePollingQuery(() => getRunDetails(runId), {
    enabled: Boolean(runId)
  });

  const details = runDetailsQuery.data;

  return (
    <div className="stack">
      <PageHeader
        title={`Run ${runId}`}
        subtitle="Detailed monitoring view for a specific Nextflow run."
        actions={
          <Link to="/dashboard" className="button button--secondary">
            Back to Dashboard
          </Link>
        }
      />

      {runDetailsQuery.isLoading && !details ? <LoadingState /> : null}
      {runDetailsQuery.error ? (
        <ErrorState message={runDetailsQuery.error} onRetry={() => void runDetailsQuery.refetch()} />
      ) : null}

      {details ? (
        <>
          <section className="card run-overview">
            <div className="run-overview__header">
              <div>
                <h2>{details.run.name || details.run.id}</h2>
                <p>{details.run.pipelineName || details.run.pipelineId || 'Unknown pipeline'}</p>
              </div>
              <StatusBadge status={details.run.status} />
            </div>

            <div className="stats-grid">
              <StatCard label="Started" value={details.run.startedAt || '-'} />
              <StatCard label="Completed" value={details.run.completedAt || '-'} />
              <StatCard label="Duration" value={details.run.duration || '-'} />
              <StatCard label="Progress" value={details.run.progress !== undefined ? `${details.run.progress}%` : '-'} />
            </div>
          </section>

          <SectionCard title="Tasks" description="Task-level execution data returned by the backend.">
            {details.tasks.length ? (
              <TasksTable tasks={details.tasks} />
            ) : (
              <EmptyState title="No tasks found" description="The backend returned an empty task list." />
            )}
          </SectionCard>

          <SectionCard title="Process Stats" description="Aggregated counters by process name.">
            {details.processStats.length ? (
              <ProcessStatsTable processStats={details.processStats} />
            ) : (
              <EmptyState title="No process stats found" description="The backend returned an empty process stats list." />
            )}
          </SectionCard>

          <SectionCard title="Artifacts" description="Reports, output files, or links associated with this run.">
            {details.artifacts.length ? (
              <ArtifactsTable artifacts={details.artifacts} />
            ) : (
              <EmptyState title="No artifacts found" description="Artifacts have not been published for this run." />
            )}
          </SectionCard>

          <SectionCard title="Events" description="Event stream associated with this run.">
            {details.events.length ? (
              <EventsTable events={details.events} />
            ) : (
              <EmptyState title="No events found" description="The backend returned an empty event feed." />
            )}
          </SectionCard>
        </>
      ) : null}
    </div>
  );
}
