/**
 * Orquestrador inicial leve (Calistenia Livre).
 * Carrega partials HTML, sincroniza catálogo/rastreador (online + offline) e conecta os módulos.
 */

import { fetchCatalog, fetchTrackerSummaryAPI, recordSessionAPI } from './api-client.js';
import {
  loadCachedCatalog,
  loadSettings,
  loadTracker,
  saveCachedCatalog,
  saveTracker,
} from './local-db.js';
import { createCatalogView } from './modules/catalog-view.js';
import { createSettingsView } from './modules/settings-view.js';
import { preloadCatalogSvgs } from './modules/svg-loader.js';
import { renderTracker } from './modules/tracker-view.js';
import { createWorkoutRunner } from './modules/workout-runner.js';
import { loadAllPartials, showScreen, showToast } from './router.js';

async function bootstrap() {
  await loadAllPartials();

  const settings = loadSettings();
  let tracker = loadTracker();
  let catalog = loadCachedCatalog();
  let pendingSession = null;

  const settingsView = createSettingsView(settings);
  settingsView.applyUI();
  settingsView.bindEvents();
  renderTracker(tracker);

  const catalogView = createCatalogView({
    getCatalog: () => catalog,
    getSettings: () => settings,
  });
  catalogView.bindEvents();

  const runner = createWorkoutRunner({
    getCatalog: () => catalog,
    getSettings: () => settings,
    onSessionReady: (session) => {
      pendingSession = session;
    },
  });
  runner.bindControls();

  document.querySelectorAll('[data-launch]').forEach((btn) => {
    btn.addEventListener('click', () => {
      runner.startWorkout(btn.getAttribute('data-launch'));
    });
  });

  document.getElementById('btnSaveAndHome')?.addEventListener('click', async () => {
    tracker.total = (tracker.total || 0) + 1;
    if (pendingSession?.sessionTag === 'A' || pendingSession?.sessionTag === 'B') {
      tracker.last = pendingSession.sessionTag;
    }
    saveTracker(tracker);
    renderTracker(tracker);

    if (pendingSession) {
      const payload = {
        clientUuid: crypto?.randomUUID ? crypto.randomUUID() : `${Date.now()}`,
        ...pendingSession,
      };
      pendingSession = null;
      try {
        await recordSessionAPI(payload);
      } catch {
        // Offline-first: já persistido localmente no tracker
      }
    }

    showScreen('screenHome');
    showToast('Treino salvo no seu histórico!');
  });

  document.getElementById('btnHomeNoSave')?.addEventListener('click', () => {
    pendingSession = null;
    showScreen('screenHome');
  });

  // Carrega catálogo oficial da API e faz cache local + pré-carga dos 18 SVGs
  try {
    const freshCatalog = await fetchCatalog();
    catalog = freshCatalog;
    saveCachedCatalog(freshCatalog);
    preloadCatalogSvgs(freshCatalog);
  } catch {
    if (catalog) {
      preloadCatalogSvgs(catalog);
    } else {
      showToast('Modo offline sem cache local de exercícios.');
    }
  }

  // Sincroniza resumo do servidor se ainda não houver histórico local
  try {
    const serverSummary = await fetchTrackerSummaryAPI();
    if (serverSummary.total > tracker.total) {
      tracker = { total: serverSummary.total, last: serverSummary.last };
      saveTracker(tracker);
      renderTracker(tracker);
    }
  } catch {
    // Segue com o tracker local em modo offline
  }
}

window.addEventListener('DOMContentLoaded', () => {
  bootstrap().catch((err) => {
    console.error('Erro ao inicializar Calistenia Livre:', err);
  });
});
