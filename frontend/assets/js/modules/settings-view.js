/**
 * Tela de configurações do treino, voz PT-BR, velocidade e tema claro/escuro.
 */

import { saveSettings } from '../local-db.js';
import { showToast } from '../router.js';
import { ensureAudioContext, SFX } from './audio-beeps.js';
import { populateVoices, speak } from './audio-speech.js';

export function createSettingsView(settings) {
  function applyUI() {
    document.documentElement.setAttribute('data-theme', settings.theme || 'dark');

    document.querySelectorAll('.segmented[data-setting]').forEach((group) => {
      const key = group.getAttribute('data-setting');
      const currentVal = String(settings[key]);
      group.querySelectorAll('.seg-btn').forEach((btn) => {
        btn.classList.toggle('active', btn.getAttribute('data-val') === currentVal);
      });
    });

    const toggleVoice = document.getElementById('toggleVoice');
    const voiceRate = document.getElementById('voiceRate');
    const voiceRateLabel = document.getElementById('voiceRateLabel');

    if (toggleVoice) toggleVoice.checked = Boolean(settings.voiceEnabled);
    if (voiceRate) voiceRate.value = settings.voiceRate;
    if (voiceRateLabel) voiceRateLabel.textContent = `${Number(settings.voiceRate).toFixed(2)}x`;
  }

  function refreshVoices() {
    const select = document.getElementById('voiceSelect');
    populateVoices(settings, select, () => saveSettings(settings));
  }

  function bindEvents() {
    document.querySelectorAll('.segmented[data-setting]').forEach((group) => {
      const key = group.getAttribute('data-setting');
      group.querySelectorAll('.seg-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          settings[key] = Number(btn.getAttribute('data-val'));
          saveSettings(settings);
          applyUI();
        });
      });
    });

    document.getElementById('toggleVoice')?.addEventListener('change', (e) => {
      settings.voiceEnabled = e.target.checked;
      saveSettings(settings);
    });

    document.getElementById('voiceSelect')?.addEventListener('change', (e) => {
      settings.voiceURI = e.target.value;
      saveSettings(settings);
    });

    document.getElementById('voiceRate')?.addEventListener('input', (e) => {
      settings.voiceRate = parseFloat(e.target.value);
      const label = document.getElementById('voiceRateLabel');
      if (label) label.textContent = `${settings.voiceRate.toFixed(2)}x`;
      saveSettings(settings);
    });

    document.getElementById('btnTestAudio')?.addEventListener('click', () => {
      ensureAudioContext();
      SFX.start();
      speak(
        'Olá! Áudio e voz do seu Personal Trainer ativados. Vamos treinar com postura e segurança!',
        settings,
      );
      showToast('Áudio desbloqueado e testado');
    });

    document.getElementById('btnToggleTheme')?.addEventListener('click', () => {
      settings.theme = settings.theme === 'dark' ? 'light' : 'dark';
      saveSettings(settings);
      applyUI();
    });

    refreshVoices();
    if ('speechSynthesis' in window) {
      window.speechSynthesis.onvoiceschanged = refreshVoices;
    }
  }

  return { applyUI, bindEvents };
}
