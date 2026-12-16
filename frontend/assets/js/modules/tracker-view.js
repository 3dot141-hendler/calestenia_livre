/**
 * Rastreador semanal de treinos e recomendação alternada A/B.
 */

export function renderTracker(tracker) {
  const next = tracker.last === 'A' ? 'B' : 'A';
  const totalEl = document.getElementById('statTotalWorkouts');
  const lastEl = document.getElementById('statLastWorkout');
  const nextEl = document.getElementById('statNextWorkout');
  const badgeEl = document.getElementById('nextSuggestionBadge');

  if (totalEl) totalEl.textContent = String(tracker.total || 0);
  if (lastEl) lastEl.textContent = tracker.last || '—';
  if (nextEl) nextEl.textContent = next;
  if (badgeEl) badgeEl.textContent = `Sugestão: Treino ${next}`;

  document.getElementById('cardTrainA')?.classList.toggle('recommended', next === 'A');
  document.getElementById('cardTrainB')?.classList.toggle('recommended', next === 'B');
}
