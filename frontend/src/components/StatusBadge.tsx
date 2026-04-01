import type { Status } from '../types';

interface StatusBadgeProps {
  status?: Status;
}

export default function StatusBadge({ status = 'UNKNOWN' }: StatusBadgeProps) {
  const normalized = String(status).toUpperCase();

  return (
    <span className={`status-badge status-badge--${normalized.toLowerCase()}`}>
      {normalized}
    </span>
  );
}
