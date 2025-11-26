export function loadMockProjects() {
    const stored = localStorage.getItem('projects')
    if (stored) {
      try { return JSON.parse(stored) } catch { /* fallthrough */ }
    }
    const now = Date.now()
    const oneDay = 24 * 60 * 60 * 1000
    const initial = [
      { id: 'p1', title: 'Investigación sobre energía', subject: 'Física', description: 'Trabajo grupal', due: new Date(now + 6 * oneDay).toISOString(), status: 'Pendiente' },
      { id: 'p2', title: 'Ensayo literario', subject: 'Lengua', description: 'Ensayo de 1000 palabras', due: new Date(now + 2 * oneDay).toISOString(), status: 'Pendiente' },
      { id: 'p3', title: 'Práctica de laboratorio', subject: 'Química', description: 'Informe y resultados', due: new Date(now + 12 * oneDay).toISOString(), status: 'Hecha' }
    ]
    localStorage.setItem('projects', JSON.stringify(initial))
    return initial
  }
  
  export function addProject(project) {
    const projects = loadMockProjects()
    const next = [...projects, project]
    localStorage.setItem('projects', JSON.stringify(next))
    return next
  }