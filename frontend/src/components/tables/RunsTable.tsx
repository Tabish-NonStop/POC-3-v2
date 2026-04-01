import { Link } from 'react-router-dom';
import type { Run } from '../../types';
import StatusBadge from '../StatusBadge';
import TableShell from './TableShell';

interface RunsTableProps {
  runs: Run[];
}

export default function RunsTable({ runs }: RunsTableProps) {
  return (
    <TableShell headers={['Run ID', 'Pipeline', 'Name', 'Status', 'Started', 'Completed', 'Progress']}>
      {runs.map((run) => (
        <tr key={run.id}>
          <td>
            <Link to={`/runs/${encodeURIComponent(run.id)}`} className="table-link">
              {run.id}
            </Link>
          </td>
          <td>{run.pipelineName || run.pipelineId || '-'}</td>
          <td>{run.name || '-'}</td>
          <td><StatusBadge status={run.status} /></td>
          <td>{run.startedAt || '-'}</td>
          <td>{run.completedAt || '-'}</td>
          <td>{run.progress !== undefined ? `${run.progress}%` : '-'}</td>
        </tr>
      ))}
    </TableShell>
  );
}
