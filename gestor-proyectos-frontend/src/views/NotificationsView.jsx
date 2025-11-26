import React from 'react'

export default function NotificationsView({ projects }) {
  const now = Date.now()
  const oneWeek = 7 * 24 * 60 * 60 * 1000

  const nearDue = projects.filter(p => {
    const dueRaw = p.final_deadline || p.due
    if (!dueRaw) return false

    const dueDate = new Date(dueRaw)
    const dueTime = dueDate.getTime()
    if (isNaN(dueTime)) return false

    const diff = dueTime - now
    return p.status !== 'Hecha' && diff <= oneWeek && diff >= 0
  })

  return (
    <div className="view">
      <h2>Notifications — Próximos vencimientos</h2>
      {nearDue.length === 0 ? (
        <div className="empty">
          No hay proyectos con menos de una semana restante.
        </div>
      ) : (
        <ul className="notif-list">
          {nearDue.map(p => {
            const dueRaw = p.final_deadline || p.due
            const dueDate = dueRaw ? new Date(dueRaw) : null

            return (
              <li key={p.id} className="notif-item">
                <div className="notif-title">{p.title}</div>
                <div className="notif-meta">
                  {(p.subject || 'Sin materia')}{' '}• vence:{' '}
                  {dueDate && !isNaN(dueDate)
                    ? dueDate.toLocaleDateString('es-MX')
                    : 'sin fecha'}
                </div>
              </li>
            )
          })}
        </ul>
      )}
    </div>
  )
}
