import { NavLink, Route, Routes } from 'react-router-dom'
import { useEffect, useState } from 'react'
import Home from '../pages/Home'
import Notes from '../pages/Notes'
import Expenses from '../pages/Expenses'
import NotFound from '../pages/NotFound'

function ProjectOne() {
  const [theme, setTheme] = useState(() => {
    return localStorage.getItem('dashboard-theme') || 'light'
  })

  useEffect(() => {
    document.body.className = theme
    localStorage.setItem('dashboard-theme', theme)
  }, [theme])

  function toggleTheme() {
    setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'))
  }

  const currentDateTime = new Date().toLocaleString()

  return (
    <div className="dashboard-wrapper">
      <div className="app-shell">
        <aside className="sidebar">
          <div>
            <h1 className="brand-title">My Dashboard</h1>
            <p className="brand-subtitle">React practice project</p>

            <nav className="sidebar-nav">
              <NavLink to="/">Home</NavLink>
              <NavLink to="/notes">Notes</NavLink>
              <NavLink to="/expenses">Expenses</NavLink>
            </nav>
          </div>

          <button className="theme-button" onClick={toggleTheme}>
            Switch to {theme === 'light' ? 'Dark' : 'Light'} Mode
          </button>
        </aside>

        <main className="main-content">
          <header className="top-header">
            <h2>Welcome Back</h2>
            <p>{currentDateTime}</p>
          </header>

          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/notes" element={<Notes />} />
            <Route path="/expenses" element={<Expenses />} />
            <Route path="*" element={<NotFound />} />
          </Routes>
        </main>
      </div>
    </div>
  )
}

export default ProjectOne