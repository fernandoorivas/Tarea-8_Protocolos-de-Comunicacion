const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function getProjects() {
  const res = await fetch(`${API_URL}/projects/`);
  if (!res.ok) {
    throw new Error(`Error al cargar proyectos: ${res.status}`);
  }
  return res.json();
}

export async function createProject(project) {
  const res = await fetch(`${API_URL}/projects/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(project),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Error al crear proyecto: ${res.status} ${text}`);
  }

  return res.json();
}

export async function updateProject(id, partial) {
  const res = await fetch(`${API_URL}/projects/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(partial),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Error al actualizar proyecto: ${res.status} ${text}`);
  }

  return res.json();
}

export async function updateProjectStatus(id, newStatus) {
  return updateProject(id, { status: newStatus });
}

export async function askAI(question, projectId = null) {
  const res = await fetch("http://localhost:8000/knowledge/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      question,
      project_id: projectId
    })
  });

  return await res.json();
}
