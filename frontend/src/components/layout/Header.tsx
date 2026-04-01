import { Link, NavLink } from 'react-router-dom';

export default function Header() {
  return (
    <header className="topbar">
      <div className="topbar__inner">
        <Link to="/" className="brand">
          <span className="brand__dot" />
          <span>Nextflow Monitor</span>
        </Link>

        <nav className="topbar__nav">
          <NavLink
            to="/"
            className={({ isActive }) => `nav-link ${isActive ? 'nav-link--active' : ''}`}
            end
          >
            Home
          </NavLink>
          <NavLink
            to="/dashboard"
            className={({ isActive }) => `nav-link ${isActive ? 'nav-link--active' : ''}`}
          >
            Dashboard
          </NavLink>
        </nav>
      </div>
    </header>
  );
}
