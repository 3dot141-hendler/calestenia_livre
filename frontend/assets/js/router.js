/**
 * Roteador de telas, carregador assíncrono de partials HTML e utilitários globais de UI.
 */

const PARTIALS = [
  { mountId: 'mountHome', url: '/partials/home.html' },
  { mountId: 'mountWorkout', url: '/partials/workout.html' },
  { mountId: 'mountSummary', url: '/partials/summary.html' },
  { mountId: 'mountDeckModal', url: '/partials/deck-modal.html' },
];

const SCREENS = ['screenHome', 'screenWorkout', 'screenSummary'];
let toastTimer = null;

export async function loadAllPartials() {
  await Promise.all(
    PARTIALS.map(async ({ mountId, url }) => {
      const target = document.getElementById(mountId);
      if (!target) return;
      const response = await fetch(url, { cache: 'no-cache' });
      if (!response.ok) {
        throw new Error(`Falha ao carregar partial ${url}: ${response.status}`);
      }
      target.innerHTML = await response.text();
    }),
  );
}

export function showScreen(screenId) {
  SCREENS.forEach((id) => {
    const el = document.getElementById(id);
    if (el) el.classList.toggle('hidden', id !== screenId);
  });
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

export function showToast(message) {
  const el = document.getElementById('toast');
  if (!el) return;
  el.textContent = message;
  el.classList.add('show');
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2400);
}

export function formatSec(totalSeconds) {
  const safe = Math.max(0, Math.ceil(totalSeconds));
  const m = Math.floor(safe / 60);
  const s = safe % 60;
  return m > 0 ? `${m}:${String(s).padStart(2, '0')}` : `${s}s`;
}
