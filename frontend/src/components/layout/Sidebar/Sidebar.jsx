import { Link, useLocation } from 'react-router-dom'
import './Sidebar.module.css'

export default function Sidebar() {
  const location = useLocation()

  return (
    <aside className="sidebar">
      <nav>
        <ul>
          <li>
            <Link to="/dashboard" className={location.pathname === '/dashboard' ? 'active' : ''}>
              <i className="fas fa-home"></i>
              <span>Dashboard</span>
            </Link>
          </li>
          <li>
            <Link to="/call-logs" className={location.pathname === '/call-logs' ? 'active' : ''}>
              <i className="fas fa-history"></i>
              <span>Call Logs</span>
            </Link>
          </li>
          <li>
            <Link to="/analytics" className={location.pathname === '/analytics' ? 'active' : ''}>
              <i className="fas fa-chart-bar"></i>
              <span>Analytics</span>
            </Link>
          </li>
          <li>
            <Link to="/recordings" className={location.pathname === '/recordings' ? 'active' : ''}>
              <i className="fas fa-file-audio"></i>
              <span>Recordings</span>
            </Link>
          </li>
        </ul>
      </nav>
    </aside>
  )
}