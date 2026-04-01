import { Link } from 'react-router-dom';
import { useDocumentTitle } from '../hooks/useDocumentTitle';

export default function NotFoundPage() {
  useDocumentTitle('Not Found');

  return (
    <div className="state-block card">
      <p className="state-block__title">Page not found</p>
      <p>The route you requested does not exist.</p>
      <Link to="/" className="button button--primary">Go Home</Link>
    </div>
  );
}
