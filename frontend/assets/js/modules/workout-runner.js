/**
 * Máquina de estados do treino guiado (PREP -> WORK -> REST -> SUMMARY).
 */

import { buildWorkoutPlanAPI } from '../api-client.js';
import { formatSec, showScreen, showToast } from '../router.js';
import { ensureAudioContext, SFX } from './audio-beeps.js';
import { speak, stopSpeech } from './audio-speech.js';
import { PrecisionTimer } from './timer-engine.js';
import { releaseWakeLock, requestWakeLock } from './wake-lock.js';
import { buildWorkoutPlanLocal } from './workout-builder.js';
import {
  renderCommonExerciseUI,
  renderPrepUI,
  renderRepTickUI,
  renderRepWorkUI,
  renderRestUI,
  renderSummaryUI,
  renderTimedWorkUI,
  renderWorkHeader,
  updatePauseButton,
  updateRing,
} from './workout-ui.js';

export function createWorkoutRunner({ getCatalog, getSettings, onSessionReady }) {
  const timer = new PrecisionTimer();
  let finishDelayId = null;

  let state = {
    mode: 'fullA',
    sessionTag: 'A',
    steps: [],
    currentIndex: 0,
    phase: 'PREP',
    startedAt: 0,
    elapsedSeconds: 0,
    completedExercises: 0,
    midCueSpoken: false,
    restPreviewSpoken: false,
    splitsSpoken: new Set(),
  };

  function clearTimers() {
    timer.stop();
    if (finishDelayId) {
      clearTimeout(finishDelayId);
      finishDelayId = null;
    }
  }

  async function resolvePlan(mode) {
    const settings = getSettings();
    try {
      return await buildWorkoutPlanAPI({
        mode,
        rounds: Number(settings.rounds) || 3,
        restTime: Number(settings.restTime) || 35,
        plankTime: Number(settings.plankTime) || 25,
      });
    } catch {
      return buildWorkoutPlanLocal(getCatalog(), mode, settings);
    }
  }

  async function startWorkout(mode) {
    ensureAudioContext();
    const plan = await resolvePlan(mode);
    if (!plan || !plan.steps?.length) {
      showToast('Catálogo de exercícios ainda carregando...');
      return;
    }

    clearTimers();
    state = {
      mode: plan.mode,
      sessionTag: plan.sessionTag || 'A',
      steps: plan.steps,
      currentIndex: 0,
      phase: 'PREP',
      startedAt: performance.now(),
      elapsedSeconds: 0,
      completedExercises: 0,
      midCueSpoken: false,
      restPreviewSpoken: false,
      splitsSpoken: new Set(),
    };

    showScreen('screenWorkout');
    requestWakeLock();
    enterPrepPhase();
  }

  function enterPrepPhase() {
    clearTimers();
    state.phase = 'PREP';
    updatePauseButton(false);

    const step = state.steps[state.currentIndex];
    const settings = getSettings();
    const prepSec = Number(settings.prepTime);

    renderCommonExerciseUI(step, state.currentIndex, state.steps.length);
    renderPrepUI(step, prepSec, {
      onStartNow: () => enterWorkPhase(),
      onRepeatPrep: () => speak(step.prepSpeech, getSettings()),
    });

    speak(step.prepSpeech, settings);
    if (prepSec === 0) return;

    timer.startCountdown(prepSec, {
      onSecond(remaining, total) {
        if (remaining <= 3 && remaining > 0) SFX.tick();
        document.getElementById('wkTimerDisplay').textContent = `${remaining}s`;
        updateRing(remaining / total, 'var(--accent-amber)');
      },
      onComplete() {
        enterWorkPhase();
      },
    });
  }

  function enterWorkPhase() {
    clearTimers();
    state.phase = 'WORK';
    state.midCueSpoken = false;
    state.splitsSpoken = new Set();
    updatePauseButton(false);

    const step = state.steps[state.currentIndex];
    renderCommonExerciseUI(step, state.currentIndex, state.steps.length);
    renderWorkHeader();
    SFX.start();

    if (step.type === 'time') {
      startTimedExecution(step);
    } else {
      startRepExecution(step);
    }
  }

  function startTimedExecution(step) {
    const settings = getSettings();
    renderTimedWorkUI(step.duration, () => finishCurrentWork());
    speak(`Começando ${step.name}. Valendo!`, settings);

    const half = Math.floor(step.duration / 2);
    timer.startCountdown(step.duration, {
      onSecond(remaining, total) {
        if (step.splits) {
          step.splits.forEach((sp) => {
            if (remaining === sp.atRemaining && !state.splitsSpoken.has(sp.atRemaining)) {
              state.splitsSpoken.add(sp.atRemaining);
              SFX.split();
              speak(sp.text, getSettings());
            }
          });
        }

        if (step.midCue && !state.midCueSpoken && remaining === half && remaining > 6) {
          state.midCueSpoken = true;
          speak(step.midCue, getSettings());
        }

        if (remaining <= 5 && remaining >= 1) {
          SFX.tick();
          speak(String(remaining), getSettings());
        }

        document.getElementById('wkTimerDisplay').textContent = formatSec(remaining);
        updateRing(remaining / total, 'var(--accent-emerald)');
      },
      onComplete() {
        finishCurrentWork();
      },
    });
  }

  function startRepExecution(step) {
    const settings = getSettings();
    const paceSec = Number(settings.repPace);
    renderRepWorkUI(step, paceSec, () => finishCurrentWork());

    if (paceSec === 0) {
      speak(`Valendo! Faça ${step.reps} repetições no seu ritmo e toque em concluir.`, settings);
      return;
    }

    speak(`Valendo! Vamos fazer ${step.reps} repetições juntos.`, settings);
    const halfRep = Math.floor(step.reps / 2);
    const stepMs = Math.round(paceSec * 1000);

    timer.startCadence(step.reps, stepMs, {
      onStep(currentRep, totalReps) {
        renderRepTickUI(currentRep, step);
        SFX.tick();
        if (currentRep === halfRep) {
          speak(`${currentRep}. Metade da série, ótima postura!`, getSettings());
        } else if (currentRep === totalReps) {
          speak(`${currentRep}! Série concluída!`, getSettings());
        } else {
          speak(String(currentRep), getSettings());
        }
      },
      onComplete() {
        finishDelayId = setTimeout(() => {
          if (state.phase === 'WORK') finishCurrentWork();
        }, 1200);
      },
    });
  }

  function finishCurrentWork() {
    clearTimers();
    state.completedExercises += 1;
    const step = state.steps[state.currentIndex];

    if (state.currentIndex >= state.steps.length - 1) {
      completeWorkout();
      return;
    }

    if (step.restAfter && step.restAfter > 0) {
      enterRestPhase(step.restAfter);
    } else {
      state.currentIndex += 1;
      enterPrepPhase();
    }
  }

  function enterRestPhase(restSeconds) {
    clearTimers();
    state.phase = 'REST';
    state.restPreviewSpoken = false;
    updatePauseButton(false);

    const nextStep = state.steps[state.currentIndex + 1];
    renderRestUI(restSeconds, nextStep, {
      onAddRest() {
        timer.addSeconds(15);
        document.getElementById('wkTimerDisplay').textContent = formatSec(timer.remainingSeconds);
      },
      onSkipRest() {
        clearTimers();
        state.currentIndex += 1;
        enterPrepPhase();
      },
    });

    speak(
      restSeconds >= 90
        ? 'Volta concluída! Excelente trabalho. Descanse 90 segundos.'
        : 'Muito bem! Descanse.',
      getSettings(),
    );

    timer.startCountdown(restSeconds, {
      onSecond(remaining, total) {
        if (remaining === 12 && !state.restPreviewSpoken && nextStep) {
          state.restPreviewSpoken = true;
          speak(`Em breve: ${nextStep.name}. Já pode ir se posicionando.`, getSettings());
        }
        if (remaining <= 3 && remaining >= 1) SFX.tick();

        document.getElementById('wkTimerDisplay').textContent = formatSec(remaining);
        updateRing(remaining / total, 'var(--accent-sky)');
      },
      onComplete() {
        SFX.restEnd();
        state.currentIndex += 1;
        enterPrepPhase();
      },
    });
  }

  function completeWorkout() {
    clearTimers();
    releaseWakeLock();
    SFX.complete();

    state.elapsedSeconds = Math.max(1, Math.round((performance.now() - state.startedAt) / 1000));
    renderSummaryUI(state.elapsedSeconds, state.completedExercises, state.sessionTag);
    if (onSessionReady) {
      onSessionReady({
        mode: state.mode,
        sessionTag: state.sessionTag,
        durationSeconds: state.elapsedSeconds,
        completedExercises: state.completedExercises,
      });
    }

    showScreen('screenSummary');
    speak(
      'Parabéns! Você concluiu o seu treino de calistenia com sucesso. Ótimo trabalho!',
      getSettings(),
    );
  }

  function bindControls() {
    document.getElementById('btnPauseResume').addEventListener('click', () => {
      if (timer.isPaused) {
        timer.resume();
        updatePauseButton(false);
        showToast('Treino retomado');
      } else {
        timer.pause();
        updatePauseButton(true);
        stopSpeech();
        showToast('Treino pausado');
      }
    });

    document.getElementById('btnReplayVoice').addEventListener('click', () => {
      ensureAudioContext();
      const step = state.steps[state.currentIndex];
      if (step) speak(step.prepSpeech, getSettings());
    });

    document.getElementById('btnPrevStep').addEventListener('click', () => {
      if (state.currentIndex > 0) {
        clearTimers();
        stopSpeech();
        state.currentIndex -= 1;
        enterPrepPhase();
      }
    });

    document.getElementById('btnNextStep').addEventListener('click', () => {
      clearTimers();
      stopSpeech();
      if (state.phase === 'PREP') {
        enterWorkPhase();
      } else if (state.phase === 'WORK') {
        finishCurrentWork();
      } else {
        state.currentIndex += 1;
        enterPrepPhase();
      }
    });

    document.getElementById('btnExitWorkout').addEventListener('click', () => {
      clearTimers();
      stopSpeech();
      releaseWakeLock();
      showScreen('screenHome');
    });
  }

  return { startWorkout, bindControls };
}
