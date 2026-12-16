/**
 * Renderização DOM da tela de treino ativo e da tela de conclusão.
 */

import { formatSec } from '../router.js';
import { renderSvgInto } from './svg-loader.js';

const RING_CIRCUMFERENCE = 2 * Math.PI * 78; // 490.09

export function updateRing(ratio, colorVar = 'var(--accent-sky)') {
  const ring = document.getElementById('wkRingProgress');
  if (!ring) return;
  const clamped = Math.max(0, Math.min(1, ratio));
  ring.style.strokeDasharray = String(RING_CIRCUMFERENCE);
  ring.style.strokeDashoffset = String(RING_CIRCUMFERENCE * (1 - clamped));
  ring.style.stroke = colorVar;
}

export function updatePauseButton(isPaused) {
  const lbl = document.getElementById('pauseLabel');
  const icon = document.getElementById('pauseIcon');
  if (!lbl || !icon) return;

  if (isPaused) {
    lbl.textContent = 'Retomar';
    icon.innerHTML = '<polygon points="5 3 19 12 5 21 5 3"/>';
  } else {
    lbl.textContent = 'Pausar';
    icon.innerHTML =
      '<rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/>';
  }
}

export function renderCommonExerciseUI(step, currentIndex, totalSteps) {
  document.getElementById('wkBlockBadge').textContent = step.blockName;
  document.getElementById('wkStepCounter').textContent = `${currentIndex + 1} / ${totalSteps}`;
  const pct = (currentIndex / totalSteps) * 100;
  document.getElementById('wkProgressFill').style.width = `${pct}%`;

  document.getElementById('wkExerciseName').textContent = step.name;
  const roundMeta = step.roundNum ? `Volta ${step.roundNum} de ${step.totalRounds} • ` : '';
  document.getElementById('wkExerciseMeta').textContent = `${roundMeta}${step.blockName}`;
  document.getElementById('wkTargetBadge').textContent =
    step.type === 'time' ? `${step.duration} segundos` : step.targetLabel;

  renderSvgInto(document.getElementById('wkIllustration'), step.id, step.svgPath);
  document.getElementById('wkExecText').textContent = step.execution;
  document.getElementById('wkBreathText').textContent = `Respiração: ${step.breathing}`;
  document.getElementById('wkErrorsText').textContent = step.errors;
}

export function renderPrepUI(step, prepSec, { onStartNow, onRepeatPrep }) {
  const badge = document.getElementById('wkPhaseBadge');
  badge.className = 'badge badge-amber';
  badge.textContent = 'PREPARE-SE';

  document.getElementById('wkNextPreview').classList.add('hidden');
  document.getElementById('wkInfoContainer').classList.remove('hidden');
  document.getElementById('wkRepCuePill').classList.add('hidden');

  const actions = document.getElementById('wkPhaseActions');
  actions.innerHTML = `
    <button id="btnStartNow" class="btn btn-success">Começar agora</button>
    <button id="btnRepeatPrep" class="btn btn-outline">Ouvir explicação novamente</button>
  `;
  document.getElementById('btnStartNow').onclick = onStartNow;
  document.getElementById('btnRepeatPrep').onclick = onRepeatPrep;

  if (prepSec === 0) {
    document.getElementById('wkTimerDisplay').textContent = 'PRONTO';
    document.getElementById('wkTimerSub').textContent = 'Toque em Começar';
  } else {
    document.getElementById('wkTimerDisplay').textContent = `${prepSec}s`;
    document.getElementById('wkTimerSub').textContent = 'Preparação';
  }
  updateRing(1, 'var(--accent-amber)');
}

export function renderWorkHeader() {
  const badge = document.getElementById('wkPhaseBadge');
  badge.className = 'badge badge-emerald';
  badge.textContent = 'EM EXECUÇÃO';
  document.getElementById('wkNextPreview').classList.add('hidden');
  document.getElementById('wkInfoContainer').classList.remove('hidden');
}

export function renderTimedWorkUI(duration, onFinishNow) {
  document.getElementById('wkRepCuePill').classList.add('hidden');
  document.getElementById('wkTimerDisplay').textContent = formatSec(duration);
  document.getElementById('wkTimerSub').textContent = 'Tempo restante';
  updateRing(1, 'var(--accent-emerald)');

  const actions = document.getElementById('wkPhaseActions');
  actions.innerHTML =
    '<button id="btnFinishWork" class="btn btn-outline">Concluir exercício agora</button>';
  document.getElementById('btnFinishWork').onclick = onFinishNow;
}

export function renderRepWorkUI(step, paceSec, onFinishNow) {
  const pill = document.getElementById('wkRepCuePill');
  const actions = document.getElementById('wkPhaseActions');
  actions.innerHTML =
    '<button id="btnFinishWork" class="btn btn-success">Concluir série agora</button>';
  document.getElementById('btnFinishWork').onclick = onFinishNow;

  pill.classList.remove('hidden');
  if (paceSec === 0) {
    document.getElementById('wkTimerDisplay').textContent = String(step.reps);
    document.getElementById('wkTimerSub').textContent = 'Repetições (Manual)';
    pill.textContent = 'Faça no seu ritmo e toque em Concluir';
    updateRing(1, 'var(--accent-emerald)');
    return;
  }

  pill.textContent = step.unilateral ? step.sideLabel[0] : 'Prepare a primeira repetição';
  document.getElementById('wkTimerDisplay').textContent = `0 / ${step.reps}`;
  document.getElementById('wkTimerSub').textContent = 'Repetições';
  updateRing(0, 'var(--accent-emerald)');
}

export function renderRepTickUI(currentRep, step) {
  document.getElementById('wkTimerDisplay').textContent = `${currentRep} / ${step.reps}`;
  updateRing(currentRep / step.reps, 'var(--accent-emerald)');

  const pill = document.getElementById('wkRepCuePill');
  if (step.unilateral && step.sideLabel?.length >= 2) {
    pill.textContent = currentRep % 2 === 1 ? step.sideLabel[0] : step.sideLabel[1];
  } else {
    pill.textContent =
      currentRep % 2 === 1
        ? 'Controle a descida e suba firme'
        : 'Ótima postura, continue respirando';
  }
}

export function renderRestUI(restSeconds, nextStep, { onAddRest, onSkipRest }) {
  const badge = document.getElementById('wkPhaseBadge');
  badge.className = 'badge badge-sky';
  badge.textContent = restSeconds >= 90 ? 'DESCANSO ENTRE VOLTAS' : 'DESCANSO';

  document.getElementById('wkExerciseName').textContent = 'Respire e recupere o fôlego';
  document.getElementById('wkExerciseMeta').textContent = 'Aproveite para beber um gole de água';
  document.getElementById('wkTargetBadge').textContent = `${restSeconds}s`;
  document.getElementById('wkRepCuePill').classList.add('hidden');
  document.getElementById('wkInfoContainer').classList.add('hidden');

  if (nextStep) {
    renderSvgInto(document.getElementById('wkIllustration'), nextStep.id, nextStep.svgPath);
    document.getElementById('wkNextPreview').classList.remove('hidden');
    document.getElementById('wkNextName').textContent = nextStep.name;
    document.getElementById('wkNextMeta').textContent = `${
      nextStep.type === 'time' ? `${nextStep.duration} segundos` : nextStep.targetLabel
    } • ${nextStep.blockName}`;
  }

  const actions = document.getElementById('wkPhaseActions');
  actions.innerHTML = `
    <button id="btnAddRest" class="btn btn-outline">+15s descanso</button>
    <button id="btnSkipRest" class="btn btn-primary">Pular descanso</button>
  `;
  document.getElementById('btnAddRest').onclick = onAddRest;
  document.getElementById('btnSkipRest').onclick = onSkipRest;

  document.getElementById('wkTimerDisplay').textContent = formatSec(restSeconds);
  document.getElementById('wkTimerSub').textContent = 'Descanso';
  updateRing(1, 'var(--accent-sky)');
}

export function renderSummaryUI(elapsedSec, completedExercises, sessionTag) {
  document.getElementById('sumDuration').textContent = formatSec(elapsedSec);
  document.getElementById('sumExercises').textContent = String(completedExercises);
  document.getElementById('sumWorkoutTag').textContent = sessionTag;
}
