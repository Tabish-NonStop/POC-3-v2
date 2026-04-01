interface StatCardProps {
  label: string;
  value: string | number;
  helpText?: string;
}

export default function StatCard({ label, value, helpText }: StatCardProps) {
  return (
    <article className="card stat-card">
      <p className="stat-card__label">{label}</p>
      <h3 className="stat-card__value">{value}</h3>
      {helpText ? <p className="stat-card__help">{helpText}</p> : null}
    </article>
  );
}
