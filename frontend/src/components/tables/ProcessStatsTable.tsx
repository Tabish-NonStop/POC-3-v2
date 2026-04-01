import type { ProcessStat } from '../../types';
import TableShell from './TableShell';

interface ProcessStatsTableProps {
  processStats: ProcessStat[];
}

export default function ProcessStatsTable({ processStats }: ProcessStatsTableProps) {
  return (
    <TableShell headers={['Process', 'Total', 'Running', 'Completed', 'Failed', 'Pending']}>
      {processStats.map((item) => (
        <tr key={item.processName}>
          <td>{item.processName}</td>
          <td>{item.total ?? '-'}</td>
          <td>{item.running ?? '-'}</td>
          <td>{item.completed ?? '-'}</td>
          <td>{item.failed ?? '-'}</td>
          <td>{item.pending ?? '-'}</td>
        </tr>
      ))}
    </TableShell>
  );
}
