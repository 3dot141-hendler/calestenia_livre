/**
 * Motor de síntese de voz (Web Speech API PT-BR) configurável por voz e velocidade.
 */

let availableVoices = [];

export function populateVoices(settings, selectElement, onPersist = null) {
  if (!('speechSynthesis' in window) || !selectElement) return;

  const voices = window.speechSynthesis.getVoices() || [];
  availableVoices = voices.filter((v) => v.lang && v.lang.toLowerCase().startsWith('pt'));
  selectElement.innerHTML = '';

  if (availableVoices.length === 0) {
    const opt = document.createElement('option');
    opt.value = '';
    opt.textContent = 'Padrão do sistema (pt-BR)';
    selectElement.appendChild(opt);
    return;
  }

  availableVoices.forEach((v) => {
    const opt = document.createElement('option');
    opt.value = v.voiceURI;
    opt.textContent = `${v.name} (${v.lang})`;
    if (v.voiceURI === settings.voiceURI) {
      opt.selected = true;
    }
    selectElement.appendChild(opt);
  });

  if (!settings.voiceURI) {
    const br = availableVoices.find((v) => v.lang.toLowerCase() === 'pt-br') || availableVoices[0];
    if (br) {
      settings.voiceURI = br.voiceURI;
      selectElement.value = br.voiceURI;
      if (onPersist) onPersist();
    }
  }
}

export function stopSpeech() {
  try {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
  } catch {
    // Ignora falha em navegadores sem Web Speech API
  }
}

export function speak(text, settings) {
  if (!settings?.voiceEnabled || !text || !('speechSynthesis' in window)) return;
  try {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = 'pt-BR';
    utter.rate = parseFloat(settings.voiceRate) || 1.05;
    utter.pitch = 1.0;

    if (settings.voiceURI && availableVoices.length) {
      const found = availableVoices.find((v) => v.voiceURI === settings.voiceURI);
      if (found) utter.voice = found;
    }
    window.speechSynthesis.speak(utter);
  } catch {
    // Falha silenciosa se síntese estiver bloqueada
  }
}
