/**
 * Carregador com cache em memória dos SVGs individuais (/assets/svg/{id}.svg).
 * Injeta o markup SVG inline para preservar os tokens CSS de tema (dark/light).
 */

const svgCache = new Map();

export async function loadSvgMarkup(exerciseId, svgPath = null) {
  if (!exerciseId) return '';
  if (svgCache.has(exerciseId)) {
    return svgCache.get(exerciseId);
  }

  const url = svgPath || `/assets/svg/${exerciseId}.svg`;
  try {
    const response = await fetch(url);
    if (!response.ok) return '';
    const markup = await response.text();
    svgCache.set(exerciseId, markup);
    return markup;
  } catch {
    return '';
  }
}

export async function renderSvgInto(container, exerciseId, svgPath = null) {
  if (!container) return;
  container.dataset.svgId = exerciseId || '';
  const markup = await loadSvgMarkup(exerciseId, svgPath);
  if (container.dataset.svgId === (exerciseId || '')) {
    container.innerHTML = markup;
  }
}

export function preloadCatalogSvgs(catalog) {
  if (!catalog) return;
  Object.values(catalog)
    .flat()
    .forEach((exercise) => {
      loadSvgMarkup(exercise.id, exercise.svgPath);
    });
}
