import React from 'react'

export default function NavBar({ active, onChange, userName, onLogout }) {
  return (
    <nav className="nav-bar">
      <ul className="nav-list">
        <li className={active === 'dashboard' ? 'active' : ''} onClick={() => onChange('dashboard')}>Dashboard</li>
        <li className={active === 'chat' ? 'active' : ''} onClick={() => onChange('chat')}>Chat IA</li>
        <li className={active === 'notifications' ? 'active' : ''} onClick={() => onChange('notifications')}>Notifications</li>
      </ul>

      <div className="nav-right">
        <div className="nav-user">{userName}</div>
        <button className="btn-logout" onClick={onLogout}>Cerrar sesión</button>
      </div>
    </nav>
  )
}