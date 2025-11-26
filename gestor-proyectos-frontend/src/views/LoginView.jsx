import React, { useState } from 'react'

export default function LoginView({ onLogin }) {
  const [nombre, setNombre] = useState('')

  function submit(e) {
    e.preventDefault()
    if (!nombre.trim()) return alert('Escribe tu nombre')
    const user = { id: 'u1', nombre: nombre.trim() }
    onLogin(user)
  }

  return (
    <div className="login-root">
      <form className="login-card" onSubmit={submit}>
        <h2>Bienvenido — Gestor Escolar</h2>
        <label>
          Nombre
          <input value={nombre} onChange={e => setNombre(e.target.value)} placeholder="Tu nombre" />
        </label>
        <button type="submit" className="btn-primary">Entrar</button>
      </form>
    </div>
  )
}