/**
 * Cliente HTTP leve para a API FastAPI (/api/v1/*) com tratamento gracioso para offline.
 */

const API_BASE = '/api/v1';

async function requestJSON(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  });
  if (!response.ok) {
    throw new Error(`HTTP ${response.status} em ${path}`);
  }
  return response.json();
}

export function fetchCatalog() {
  return requestJSON('/exercicios/catalogo');
}

export function buildWorkoutPlanAPI(payload) {
  return requestJSON('/treinos/montar', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}

export function recordSessionAPI(payload) {
  return requestJSON('/sessoes', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}

export function fetchTrackerSummaryAPI() {
  return requestJSON('/sessoes/resumo');
}
