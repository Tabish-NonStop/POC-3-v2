interface ErrorStateProps {
  message: string;
  onRetry?: () => void;
}

export default function ErrorState({ message, onRetry }: ErrorStateProps) {
  return (
    <div className="state-block state-block--error">
      <p className="state-block__title">Could not load data</p>
      <p>{message}</p>
      {onRetry ? (
        <button className="button button--primary" onClick={onRetry}>
          Retry
        </button>
      ) : null}
    </div>
  );
}
