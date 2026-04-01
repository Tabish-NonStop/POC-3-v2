import type { Artifact } from '../../types';
import TableShell from './TableShell';

interface ArtifactsTableProps {
  artifacts: Artifact[];
}

export default function ArtifactsTable({ artifacts }: ArtifactsTableProps) {
  return (
    <TableShell headers={['Artifact ID', 'Name', 'Type', 'Path', 'Size', 'Link']}>
      {artifacts.map((artifact) => (
        <tr key={artifact.id}>
          <td>{artifact.id}</td>
          <td>{artifact.name || '-'}</td>
          <td>{artifact.type || '-'}</td>
          <td className="truncate-cell" title={artifact.path}>{artifact.path || '-'}</td>
          <td>{artifact.size ?? '-'}</td>
          <td>
            {artifact.url ? (
              <a className="table-link" href={artifact.url} target="_blank" rel="noreferrer">
                Open
              </a>
            ) : '-'}
          </td>
        </tr>
      ))}
    </TableShell>
  );
}
