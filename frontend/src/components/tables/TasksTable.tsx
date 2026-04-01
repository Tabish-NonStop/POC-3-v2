import type { Task } from '../../types';
import StatusBadge from '../StatusBadge';
import TableShell from './TableShell';

interface TasksTableProps {
  tasks: Task[];
}

export default function TasksTable({ tasks }: TasksTableProps) {
  return (
    <TableShell headers={['Task ID', 'Process', 'Status', 'Hash', 'Tag', 'Attempt', 'Work Dir']}>
      {tasks.map((task) => (
        <tr key={task.id}>
          <td>{task.id}</td>
          <td>{task.processName || '-'}</td>
          <td><StatusBadge status={task.status} /></td>
          <td>{task.hash || '-'}</td>
          <td>{task.tag || '-'}</td>
          <td>{task.attempt || '-'}</td>
          <td className="truncate-cell" title={task.workDir}>{task.workDir || '-'}</td>
        </tr>
      ))}
    </TableShell>
  );
}
