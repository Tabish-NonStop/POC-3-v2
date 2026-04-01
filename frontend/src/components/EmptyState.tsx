interface EmptyStateProps {
  title: string;
  description?: string;
}

export default function EmptyState({ title, description }: EmptyStateProps) {
  return (
    <div className="state-block">
      <p className="state-block__title">{title}</p>
      {description ? <p>{description}</p> : null}
    </div>
  );
}
