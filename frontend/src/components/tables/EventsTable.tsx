import type { EventItem } from '../../types';
import StatusBadge from '../StatusBadge';
import TableShell from './TableShell';

interface EventsTableProps {
  events: EventItem[];
}

export default function EventsTable({ events }: EventsTableProps) {
  return (
    <TableShell headers={['Event ID', 'Type', 'Timestamp', 'Status', 'Message']}>
      {events.map((event) => (
        <tr key={event.id}>
          <td>{event.id}</td>
          <td>{event.type || '-'}</td>
          <td>{event.timestamp || '-'}</td>
          <td>{event.status ? <StatusBadge status={event.status} /> : '-'}</td>
          <td>{event.message || '-'}</td>
        </tr>
      ))}
    </TableShell>
  );
}
