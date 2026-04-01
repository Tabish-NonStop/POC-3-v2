import PageHeader from '../components/PageHeader';
import StatCard from '../components/StatCard';
import SectionCard from '../components/SectionCard';
import LoadingState from '../components/LoadingState';
import ErrorState from '../components/ErrorState';
import EmptyState from '../components/EmptyState';
import PipelinesTable from '../components/tables/PipelinesTable';
import RunsTable from '../components/tables/RunsTable';
import { getActiveRuns, getPipelines, getRuns } from '../api/dashboard';
import { usePollingQuery } from '../hooks/usePollingQuery';
import { useDocumentTitle } from '../hooks/useDocumentTitle';

export default function DashboardPage() {
  useDocumentTitle('Dashboard');

  const pipelinesQuery = usePollingQuery(getPipelines);
  const runsQuery = usePollingQuery(getRuns);
  const activeRunsQuery = usePollingQuery(getActiveRuns);

  const isLoading =
    pipelinesQuery.isLoading || runsQuery.isLoading || activeRunsQuery.isLoading;

  const hasError = pipelinesQuery.error || runsQuery.error || activeRunsQuery.error;

  const pipelines = pipelinesQuery.data ?? [];
  const runs = runsQuery.data ?? [];
  const activeRuns = activeRunsQuery.data ?? [];

  const statusSummary = {
    totalPipelines: pipelines.length,
    totalRuns: runs.length,
    activeRuns: activeRuns.length
  };

  return (
    <div className="stack">
      <PageHeader
        title="Dashboard"
        subtitle="Live view of all pipelines and runs across your Nextflow environment."
      />

      <div className="stats-grid">
        <StatCard label="Pipelines" value={statusSummary.totalPipelines} />
        <StatCard label="Total Runs" value={statusSummary.totalRuns} />
        <StatCard label="Active Runs" value={statusSummary.activeRuns} />
      </div>

      {isLoading && !pipelines.length && !runs.length ? <LoadingState /> : null}
      {hasError ? (
        <ErrorState
          message={hasError}
          onRetry={() => {
            void pipelinesQuery.refetch();
            void runsQuery.refetch();
            void activeRunsQuery.refetch();
          }}
        />
      ) : null}

      <SectionCard title="Pipelines" description="All discovered pipelines and their latest status.">
        {pipelines.length ? (
          <PipelinesTable pipelines={pipelines} />
        ) : (
          <EmptyState title="No pipelines found" description="Waiting for pipeline data from the backend." />
        )}
      </SectionCard>

      <SectionCard title="Active Runs" description="Runs currently in progress or recently active.">
        {activeRuns.length ? (
          <RunsTable runs={activeRuns} />
        ) : (
          <EmptyState title="No active runs" description="Nothing is actively running right now." />
        )}
      </SectionCard>

      <SectionCard title="All Runs" description="Historical and live runs across all pipelines.">
        {runs.length ? (
          <RunsTable runs={runs} />
        ) : (
          <EmptyState title="No runs found" description="The backend has not returned any runs yet." />
        )}
      </SectionCard>
    </div>
  );
}
