/**
 * Screen Wake Lock API: mantém a tela do celular acesa durante o treino ativo
 * e readquire o bloqueio automaticamente ao retornar para a aba.
 */

let wakeLockSentinel = null;
let shouldKeepAwake = false;

export async function requestWakeLock() {
  shouldKeepAwake = true;
  try {
    if ('wakeLock' in navigator && document.visibilityState === 'visible') {
      wakeLockSentinel = await navigator.wakeLock.request('screen');
      wakeLockSentinel.addEventListener('release', () => {
        wakeLockSentinel = null;
      });
    }
  } catch {
    // Navegador sem suporte ou bateria crítica
  }
}

export async function releaseWakeLock() {
  shouldKeepAwake = false;
  try {
    if (wakeLockSentinel) {
      await wakeLockSentinel.release();
      wakeLockSentinel = null;
    }
  } catch {
    wakeLockSentinel = null;
  }
}

document.addEventListener('visibilitychange', () => {
  if (shouldKeepAwake && document.visibilityState === 'visible' && !wakeLockSentinel) {
    requestWakeLock();
  }
});
