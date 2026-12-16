/**
 * Modal do Deck de Exercícios (18 movimentos organizados nos 4 blocos).
 */

import { ensureAudioContext } from './audio-beeps.js';
import { speak, stopSpeech } from './audio-speech.js';
import { loadSvgMarkup } from './svg-loader.js';

export function createCatalogView({ getCatalog, getSettings }) {
  async function renderDeck(blockKey) {
    const catalog = getCatalog();
    const list = catalog?.[blockKey] || [];
    const container = document.getElementById('deckList');
    if (!container) return;

    const svgs = await Promise.all(list.map((ex) => loadSvgMarkup(ex.id, ex.svgPath)));

    container.innerHTML = list
      .map(
        (ex, i) => `
        <div class="deck-card">
          <div class="deck-card-header">
            <div>
              <span class="badge badge-sky">${i + 1}. ${ex.blockName}</span>
              <h4 class="deck-card-title">${ex.name}</h4>
              <span class="deck-card-target">${ex.targetLabel}</span>
            </div>
            <button class="btn btn-outline btn-compact" data-speak-ex="${blockKey}:${i}">
              Ouvir
            </button>
          </div>
          <div class="illustration-box deck-illustration">
            ${svgs[i] || ''}
          </div>
          <div class="info-box info-box-exec">
            <div class="info-box-title">Como Fazer</div>
            <p>${ex.execution}</p>
            <p class="breath-note">Respiração: ${ex.breathing}</p>
          </div>
          <div class="info-box info-box-warn deck-warn-box">
            <div class="info-box-title">Erros a Evitar</div>
            <p>${ex.errors}</p>
          </div>
        </div>
      `,
      )
      .join('');

    container.querySelectorAll('[data-speak-ex]').forEach((btn) => {
      btn.onclick = () => {
        ensureAudioContext();
        const [blk, idx] = btn.getAttribute('data-speak-ex').split(':');
        const ex = getCatalog()?.[blk]?.[Number(idx)];
        if (ex) speak(ex.prepSpeech, getSettings());
      };
    });
  }

  function closeModal() {
    stopSpeech();
    document.getElementById('deckModal')?.classList.add('hidden');
  }

  function bindEvents() {
    document.getElementById('btnOpenDeck')?.addEventListener('click', () => {
      document.querySelectorAll('#deckTabs .seg-btn').forEach((btn) => {
        btn.classList.toggle('active', btn.getAttribute('data-deck') === 'warmup');
      });
      renderDeck('warmup');
      document.getElementById('deckModal')?.classList.remove('hidden');
    });

    document.getElementById('btnCloseDeck')?.addEventListener('click', closeModal);

    document.getElementById('deckModal')?.addEventListener('click', (e) => {
      if (e.target.id === 'deckModal') closeModal();
    });

    document.querySelectorAll('#deckTabs .seg-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        document
          .querySelectorAll('#deckTabs .seg-btn')
          .forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        renderDeck(btn.getAttribute('data-deck'));
      });
    });
  }

  return { bindEvents, renderDeck };
}
