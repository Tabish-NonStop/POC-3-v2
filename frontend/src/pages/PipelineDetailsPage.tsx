import { Link, useParams } from 'react-router-dom';
import PageHeader from '../components/PageHeader';
import SectionCard from '../components/SectionCard';
import LoadingState from '../components/LoadingState';
import ErrorState from '../components/ErrorState';
import EmptyState from '../components/EmptyState';
import RunsTable from '../components/tables/RunsTable';
import { getPipelines, getRuns } from '../api/dashboard';
import { usePollingQuery } from '../hooks/usePollingQuery';
import { useDocumentTitle } from '../hooks/useDocumentTitle';

export default function PipelineDetailsPage() {
  const { pipelineId = '' } = useParams();
  useDocumentTitle(`Pipeline ${pipelineId}`);

  const pipelinesQuery = usePollingQuery(getPipelines);
  const runsQuery = usePollingQuery(getRuns);

  const pipeline = (pipelinesQuery.data ?? []).find((item) => item.id === pipelineId);
  const filteredRuns = (runsQuery.data ?? []).filter(
    (run) => run.pipelineId === pipelineId || run.pipelineName === pipelineId
  );

  const error = pipelinesQuery.error || runsQuery.error;

  return (
    <div className="stack">
      <PageHeader
        title={pipeline?.name || `Pipeline ${pipelineId}`}
        subtitle="Run history and live activity for a specific pipeline."
        actions={
          <Link to="/dashboard" className="button button--secondary">
            Back to Dashboard
          </Link>
        }
      />

      {(pipelinesQuery.isLoading || runsQuery.isLoading) && !pipeline && !filteredRuns.length ? (
        <LoadingState />
      ) : null}

      {error ? <ErrorState message={error} onRetry={() => { void pipelinesQuery.refetch(); void runsQuery.refetch(); }} /> : null}

      <SectionCard
        title="Pipeline Summary"
        description="Basic details inferred from the dashboard feed."
      >
        {pipeline ? (
          <div className="summary-grid">
            <div><span className="summary-label">Pipeline ID</span><strong>{pipeline.id}</strong></div>
            <div><span className="summary-label">Latest Status</span><strong>{pipeline.latestStatus}</strong></div>
            <div><span className="summary-label">Total Runs</span><strong>{pipeline.totalRuns ?? '-'}</strong></div>
            <div><span className="summary-label">Active Runs</span><strong>{pipeline.activeRuns ?? '-'}</strong></div>
          </div>
        ) : (
          <EmptyState
            title="Pipeline metadata not found"
            description="The pipeline may exist only in the runs feed or the backend may use a different identifier."
          />
        )}
      </SectionCard>

      <SectionCard title="Runs" description="All runs associated with this pipeline.">
        {filteredRuns.length ? (
          <RunsTable runs={filteredRuns} />
        ) : (
          <EmptyState title="No runs found for this pipeline" description="Check whether the pipeline identifier matches the backend payload." />
        )}
      </SectionCard>
    </div>
  );
}
