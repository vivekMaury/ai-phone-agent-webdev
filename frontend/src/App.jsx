import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './contexts/AuthContext/AuthContext'
import Header from './components/layout/Header/Header'
import Sidebar from './components/layout/Sidebar/Sidebar'
import Dashboard from './pages/Dashboard/Dashboard'
import CallLogs from './pages/CallLogs/CallLogs'
import Analytics from './pages/Analytics/Analytics'
import Recordings from './pages/Recordings/Recordings'
import Login from './pages/Auth/Login/Login'
import './App.css'

function App() {
  return (
    <AuthProvider>
      <Router>
        <div className="app">
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="*" element={
              <>
                <Header />
                <div className="app-body">
                  <Sidebar />
                  <div className="app-content">
                    <Routes>
                      <Route path="/" element={<Dashboard />} />
                      <Route path="/dashboard" element={<Dashboard />} />
                      <Route path="/call-logs" element={<CallLogs />} />
                      <Route path="/analytics" element={<Analytics />} />
                      <Route path="/recordings" element={<Recordings />} />
                    </Routes>
                  </div>
                </div>
              </>
            } />
          </Routes>
        </div>
      </Router>
    </AuthProvider>
  )
}

export default App