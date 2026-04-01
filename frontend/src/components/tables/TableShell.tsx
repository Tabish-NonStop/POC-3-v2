import type { ReactNode } from 'react';

interface TableShellProps {
  headers: string[];
  children: ReactNode;
}

export default function TableShell({ headers, children }: TableShellProps) {
  return (
    <div className="table-wrap">
      <table className="data-table">
        <thead>
          <tr>
            {headers.map((header) => (
              <th key={header}>{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}
