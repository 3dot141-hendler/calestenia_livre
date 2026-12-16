/**
 * Persistência local (localStorage) mantendo compatibilidade com as chaves do MVP
 * e fornecendo cache offline para o catálogo de exercícios.
 */

const STORAGE_SETTINGS_KEY = 'calistenia_pt_settings_v1';
const STORAGE_TRACKER_KEY = 'calistenia_pt_tracker_v1';
const STORAGE_CATALOG_KEY = 'calistenia_livre_catalog_cache_v1';

export const DEFAULT_SETTINGS = {
  rounds: 3,
  restTime: 35,
  plankTime: 25,
  prepTime: 15,
  repPace: 3,
  voiceEnabled: true,
  voiceURI: '',
  voiceRate: 1.05,
  theme: 'dark',
};

const DEFAULT_TRACKER = {
  total: 0,
  last: null,
};

function loadJSON(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? Object.assign({}, fallback, JSON.parse(raw)) : Object.assign({}, fallback);
  } catch {
    return Object.assign({}, fallback);
  }
}

function saveJSON(key, data) {
  try {
    localStorage.setItem(key, JSON.stringify(data));
  } catch {
    // Ignora falha de quota em navegação privada
  }
}

export function loadSettings() {
  return loadJSON(STORAGE_SETTINGS_KEY, DEFAULT_SETTINGS);
}

export function saveSettings(settings) {
  saveJSON(STORAGE_SETTINGS_KEY, settings);
}

export function loadTracker() {
  return loadJSON(STORAGE_TRACKER_KEY, DEFAULT_TRACKER);
}

export function saveTracker(tracker) {
  saveJSON(STORAGE_TRACKER_KEY, tracker);
}

export function loadCachedCatalog() {
  try {
    const raw = localStorage.getItem(STORAGE_CATALOG_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export function saveCachedCatalog(catalog) {
  saveJSON(STORAGE_CATALOG_KEY, catalog);
}
