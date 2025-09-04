import './Dashboard.module.css'

export default function Dashboard() {
  return (
    <div className="dashboard">
      <h2>Dashboard Overview</h2>
      <div className="stats-cards">
        <div className="stat-card">
          <div className="stat-icon blue">
            <i className="fas fa-phone"></i>
          </div>
          <div className="stat-info">
            <h3>1,247</h3>
            <p>Total Calls</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon green">
            <i className="fas fa-check-circle"></i>
          </div>
          <div className="stat-info">
            <h3>924</h3>
            <p>Resolved</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon pink">
            <i className="fas fa-clock"></i>
          </div>
          <div className="stat-info">
            <h3>183</h3>
            <p>Pending</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon purple">
            <i className="fas fa-chart-line"></i>
          </div>
          <div className="stat-info">
            <h3>89%</h3>
            <p>Success Rate</p>
          </div>
        </div>
      </div>
    </div>
  )
}