import React, { useState } from 'react'
import Modal from '../components/Modal'
import { createProject, updateProjectStatus } from '../api/client'

export default function DashboardView({ projects, setProjects }) {
  const [showAdd, setShowAdd] = useState(false)
  const [form, setForm] = useState({ title: '', subject: '', description: '', due: '' })
  const [saving, setSaving] = useState(false)

  function openAdd() {
    setForm({ title: '', subject: '', description: '', due: '' })
    setShowAdd(true)
  }

  async function handleConfirm() {
    if (!form.title || !form.due) {
      alert('Llena el título y la fecha límite')
      return
    }

    const payload = {
      title: form.title,
      subject: form.subject || null,
      description: form.description || null,
      final_deadline: form.due,
    }

    try {
      setSaving(true)
      const created = await createProject(payload)
      setProjects(prev => [...prev, created])
      setShowAdd(false)
    } catch (err) {
      console.error('Error al crear proyecto:', err)
      alert('No se pudo crear el proyecto en el servidor')
    } finally {
      setSaving(false)
    }
  }

  async function toggleStatus(id, currentStatus) {
    const newStatus = currentStatus === 'Pendiente' ? 'Hecha' : 'Pendiente'

    try {
      const updated = await updateProjectStatus(id, newStatus)
      setProjects(prev =>
        prev.map(p => (p.id === id ? updated : p))
      )
    } catch (err) {
      console.error('Error al actualizar estado:', err)
      alert('No se pudo actualizar el estado del proyecto en el servidor')
    }
  }

  return (
    <div className="view">
      
      {/* ENCABEZADO CENTRADO */}
      <div className="view-header">
        <h2>Dashboard — Proyectos Activos</h2>
        <button className="btn" onClick={openAdd}>Agregar</button>
      </div>

      {/* LISTA DE PROYECTOS CENTRADA */}
      <div className="projects-grid">
        {projects.map(p => {
          const dueRaw = p.final_deadline || p.due
          let dueText = 'Sin fecha'
          if (dueRaw) {
            const d = new Date(dueRaw)
            dueText = isNaN(d) ? 'Fecha inválida' : d.toLocaleDateString('es-MX')
          }

          const status = p.status || 'Pendiente'

          return (
            <div className="project-card" key={p.id}>
              <div className="project-head">
                <div className="project-title">{p.title}</div>
                <div className={`pill ${status === 'Hecha' ? 'done' : ''}`}>
                  {status}
                </div>
              </div>

              <div className="project-sub">
                {p.subject || 'Sin materia'} • vence: {dueText}
              </div>

              <div className="project-desc">
                {p.description || 'Sin descripción'}
              </div>

              <div className="project-actions">
                <button
                  className="btn-sm"
                  onClick={() => toggleStatus(p.id, status)}
                >
                  {status === 'Pendiente' ? 'Marcar Hecha' : 'Marcar Pendiente'}
                </button>
              </div>
            </div>
          )
        })}
      </div>

      {/* MODAL */}
      <Modal visible={showAdd} title="Agregar Proyecto" onClose={() => setShowAdd(false)}>
        <div className="form-row">
          <label>Título del proyecto
            <input
              value={form.title}
              onChange={e => setForm(s => ({ ...s, title: e.target.value }))}
            />
          </label>
          <label>Materia
            <input
              value={form.subject}
              onChange={e => setForm(s => ({ ...s, subject: e.target.value }))}
            />
          </label>
          <label>Descripción
            <textarea
              value={form.description}
              onChange={e => setForm(s => ({ ...s, description: e.target.value }))}
            />
          </label>
          <label>Fecha límite
            <input
              type="date"
              value={form.due}
              onChange={e => setForm(s => ({ ...s, due: e.target.value }))}
            />
          </label>
          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.5rem' }}>
            <button className="btn" onClick={() => setShowAdd(false)}>Cancelar</button>
            <button className="btn-primary" onClick={handleConfirm} disabled={saving}>
              {saving ? 'Guardando...' : 'Confirmar'}
            </button>
          </div>
        </div>
      </Modal>
    </div>
  )
}
