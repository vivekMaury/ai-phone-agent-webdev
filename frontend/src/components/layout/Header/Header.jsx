import './Header.module.css'

export default function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <h1>AI Phone Agent Dashboard</h1>
        <div className="user-menu">
          <div className="user-avatar">AD</div>
          <div className="user-name">Admin User</div>
        </div>
      </div>
    </header>
  )
}