/**
 * Montador local de circuitos de treino (fallback offline que espelha o motor puro do backend).
 */

const SESSION_TAG_MAP = {
  fullA: 'A',
  fullB: 'B',
  circuitA: 'A',
  circuitB: 'B',
  warmup: 'Aquec.',
  cooldown: 'Along.',
};

export function buildWorkoutPlanLocal(catalog, mode, settings) {
  const steps = [];
  const rounds = Number(settings.rounds) || 3;
  const restBetween = Number(settings.restTime) || 35;

  const addBlock = (list, roundNum = null, totalRounds = null, withRest = false) => {
    (list || []).forEach((ex, idx) => {
      const duration = ex.durationKey ? Number(settings[ex.durationKey]) || ex.duration : ex.duration;
      const isLastInRound = idx === list.length - 1;
      const isLastRound = !totalRounds || roundNum === totalRounds;
      let restAfter = 0;
      if (withRest) {
        if (!isLastInRound) restAfter = restBetween;
        else if (!isLastRound) restAfter = 90;
      }
      steps.push({
        ...ex,
        duration,
        roundNum,
        totalRounds,
        restAfter,
      });
    });
  };

  if (mode === 'fullA' || mode === 'warmup') addBlock(catalog.warmup);
  if (mode === 'fullA' || mode === 'circuitA') {
    for (let r = 1; r <= rounds; r += 1) addBlock(catalog.circuitA, r, rounds, true);
  }
  if (mode === 'fullB' || mode === 'circuitB') {
    if (mode === 'fullB') addBlock(catalog.warmup);
    for (let r = 1; r <= rounds; r += 1) addBlock(catalog.circuitB, r, rounds, true);
  }
  if (mode === 'fullA' || mode === 'fullB' || mode === 'cooldown') {
    addBlock(catalog.cooldown);
  }

  return {
    mode,
    sessionTag: SESSION_TAG_MAP[mode] || 'A',
    totalSteps: steps.length,
    steps,
  };
}
