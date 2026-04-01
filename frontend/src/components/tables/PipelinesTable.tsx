import { Link } from 'react-router-dom';
import type { Pipeline } from '../../types';
import StatusBadge from '../StatusBadge';
import TableShell from './TableShell';

interface PipelinesTableProps {
  pipelines: Pipeline[];
}

export default function PipelinesTable({ pipelines }: PipelinesTableProps) {
  return (
    <TableShell headers={['Pipeline', 'Latest Status', 'Total Runs', 'Active Runs', 'Last Updated']}>
      {pipelines.map((pipeline) => (
        <tr key={pipeline.id}>
          <td>
            <Link to={`/pipelines/${encodeURIComponent(pipeline.id)}`} className="table-link">
              {pipeline.name}
            </Link>
          </td>
          <td><StatusBadge status={pipeline.latestStatus} /></td>
          <td>{pipeline.totalRuns ?? '-'}</td>
          <td>{pipeline.activeRuns ?? '-'}</td>
          <td>{pipeline.lastUpdated || '-'}</td>
        </tr>
      ))}
    </TableShell>
  );
}
