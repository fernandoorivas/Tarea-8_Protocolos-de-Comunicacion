import React, { useEffect, useState } from 'react'
import './App.css';
import NavBar from './components/NavBar'
import LoginView from './views/LoginView'
import DashboardView from './views/DashboardView'
import ChatAIView from './views/ChatAIView'
import NotificationsView from './views/NotificationsView'

import { getProjects } from './api/client'

export default function App() {
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem('usuario')) || null
    } catch {
      return null
    }
  })

  const [activeView, setActiveView] = useState('dashboard')
  const [projects, setProjects] = useState([])
  const [loadingProjects, setLoadingProjects] = useState(false)
  const [errorProjects, setErrorProjects] = useState(null)

  useEffect(() => {
    async function fetchProjects() {
      setLoadingProjects(true)
      setErrorProjects(null)
      try {
        const data = await getProjects()
        setProjects(data)
      } catch (err) {
        console.error('Error al cargar proyectos desde el backend:', err)
        setErrorProjects('No se pudieron cargar los proyectos')
      } finally {
        setLoadingProjects(false)
      }
    }

    if (user) {
      fetchProjects()
    }
  }, [user])

  useEffect(() => {
    if (projects) {
      localStorage.setItem('projects', JSON.stringify(projects))
    }
  }, [projects])

  function handleLogin(usuario) {
    setUser(usuario)
    localStorage.setItem('usuario', JSON.stringify(usuario))
    setActiveView('dashboard')
  }

  function handleLogout() {
    setUser(null)
    localStorage.removeItem('usuario')
    setProjects([])
    setActiveView('dashboard')
  }

  return (
    <div className="app-root">
      {!user ? (
        <LoginView onLogin={handleLogin} />
      ) : (
        <div className="app-shell">
          <header className="app-header">
            <div className="brand">Gestor Escolar</div>
            <NavBar
              active={activeView}
              onChange={setActiveView}
              userName={user.nombre}
              onLogout={handleLogout}
            />
          </header>

          <main className="app-main">
            <div
              style={{ display: activeView === 'dashboard' ? 'block' : 'none' }}
              aria-hidden={activeView !== 'dashboard'}
            >
              {loadingProjects && <p>Cargando proyectos...</p>}
              {errorProjects && <p style={{ color: 'red' }}>{errorProjects}</p>}
              {!loadingProjects && !errorProjects && (
                <DashboardView projects={projects} setProjects={setProjects} />
              )}
            </div>

            <div
              style={{ display: activeView === 'chat' ? 'block' : 'none' }}
              aria-hidden={activeView !== 'chat'}
            >
              <ChatAIView />
            </div>

            <div
              style={{ display: activeView === 'notifications' ? 'block' : 'none' }}
              aria-hidden={activeView !== 'notifications'}
            >
              <NotificationsView projects={projects} />
            </div>
          </main>

          <footer className="app-footer">
            Gestor Escolar • Usuario: {user.nombre}
          </footer>
        </div>
      )}
    </div>
  )
}
