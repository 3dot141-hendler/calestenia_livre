/**
 * Cronômetro de alta precisão baseado em delta de timestamp (performance.now()).
 * Evita drift de setInterval em dispositivos móveis em modo de economia de bateria.
 */

const POLL_MS = 100;

export class PrecisionTimer {
  constructor() {
    this._intervalId = null;
    this._mode = null; // 'countdown' | 'cadence'
    this._paused = false;

    // Estado countdown
    this._totalMs = 0;
    this._remainingMs = 0;
    this._lastTickAt = 0;
    this._lastWholeSecond = null;

    // Estado cadência de repetições
    this._stepMs = 0;
    this._elapsedMs = 0;
    this._stepCount = 0;
    this._maxSteps = 0;

    // Callbacks
    this._onSecond = null;
    this._onStep = null;
    this._onComplete = null;
  }

  stop() {
    if (this._intervalId) {
      clearInterval(this._intervalId);
      this._intervalId = null;
    }
    this._mode = null;
    this._paused = false;
  }

  pause() {
    if (!this._mode || this._paused) return;
    this._syncDelta();
    this._paused = true;
  }

  resume() {
    if (!this._mode || !this._paused) return;
    this._paused = false;
    this._lastTickAt = performance.now();
  }

  get isPaused() {
    return this._paused;
  }

  get remainingSeconds() {
    return Math.max(0, Math.ceil(this._remainingMs / 1000));
  }

  get totalSeconds() {
    return Math.max(1, Math.round(this._totalMs / 1000));
  }

  addSeconds(extraSeconds) {
    if (this._mode !== 'countdown') return;
    const extraMs = extraSeconds * 1000;
    this._remainingMs += extraMs;
    this._totalMs += extraMs;
    this._lastWholeSecond = Math.ceil(this._remainingMs / 1000);
  }

  startCountdown(seconds, { onSecond, onComplete }) {
    this.stop();
    this._mode = 'countdown';
    this._totalMs = seconds * 1000;
    this._remainingMs = this._totalMs;
    this._lastWholeSecond = seconds;
    this._lastTickAt = performance.now();
    this._onSecond = onSecond;
    this._onComplete = onComplete;

    this._intervalId = setInterval(() => this._tickCountdown(), POLL_MS);
  }

  startCadence(totalSteps, stepMs, { onStep, onComplete }) {
    this.stop();
    this._mode = 'cadence';
    this._stepMs = stepMs;
    this._elapsedMs = 0;
    this._stepCount = 0;
    this._maxSteps = totalSteps;
    this._lastTickAt = performance.now();
    this._onStep = onStep;
    this._onComplete = onComplete;

    this._intervalId = setInterval(() => this._tickCadence(), POLL_MS);
  }

  _syncDelta() {
    const now = performance.now();
    const delta = Math.max(0, now - this._lastTickAt);
    this._lastTickAt = now;
    if (this._mode === 'countdown') {
      this._remainingMs = Math.max(0, this._remainingMs - delta);
    } else if (this._mode === 'cadence') {
      this._elapsedMs += delta;
    }
  }

  _tickCountdown() {
    if (this._paused) return;
    this._syncDelta();

    const currentWhole = Math.ceil(this._remainingMs / 1000);
    if (this._remainingMs <= 0) {
      const done = this._onComplete;
      this.stop();
      if (done) done();
      return;
    }

    if (currentWhole < this._lastWholeSecond) {
      // Dispara cada segundo inteiro atravessado (mesmo após throttling)
      for (let sec = this._lastWholeSecond - 1; sec >= currentWhole; sec -= 1) {
        if (this._onSecond) {
          this._onSecond(sec, this.totalSeconds);
        }
      }
      this._lastWholeSecond = currentWhole;
    }
  }

  _tickCadence() {
    if (this._paused) return;
    this._syncDelta();

    const expectedSteps = Math.min(this._maxSteps, Math.floor(this._elapsedMs / this._stepMs));
    while (this._stepCount < expectedSteps) {
      this._stepCount += 1;
      const current = this._stepCount;
      if (this._onStep) {
        this._onStep(current, this._maxSteps);
      }
      if (current >= this._maxSteps) {
        const done = this._onComplete;
        this.stop();
        if (done) done();
        return;
      }
    }
  }
}
