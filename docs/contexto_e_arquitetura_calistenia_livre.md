# CALISTENIA LIVRE — Documento Mestre de Contexto, Arquitetura e Roadmap

> **Instrução para a IA no PyCharm:**
> Leia este documento integralmente antes de criar qualquer pasta ou arquivo. Ele define a visão do produto, o protocolo obrigatório de escrita de código, a decomposição do MVP legado (`legacy/calistenia_personal_trainer.html`), a arquitetura super-modular e o plano de execução em estágios. Execute **uma etapa por vez** e aguarde validação antes de avançar.

---

## 1. Visão Geral do Produto

* **Nome:** Calistenia Livre
* **Proposta:** Aplicativo de calistenia guiada em casa com Personal Trainer em áudio, ilustrações/vídeos em loop, foco em segurança articular (zero impacto para iniciantes) e acompanhamento de evolução corporal.
* **Plataformas Alvo:**
  1. **Versão Web / PWA:** Hospedada em servidor **Oracle Cloud Ubuntu ARM64** (`linux/arm64`), funcionando offline-first no navegador do celular e desktop.
  2. **Aplicativo Android (Fase inicial mobile):** Empacotamento do frontend modular via **Capacitor** (ou cliente **Flutter** dedicado no futuro consumindo a mesma API `/api/v1/*`).
* **Referência Inicial (MVP Validado):** `legacy/calistenia_personal_trainer.html` (monólito funcional com 18 exercícios, cronômetro circular, Web Speech API, bipes Web Audio API, Wake Lock e rastreador semanal em `localStorage`).

---

## 2. Protocolo Obrigatório de Escrita de Código (Regra de Ouro)

Todo e qualquer código desenvolvido no projeto (**Python, JavaScript, HTML, CSS, SQL**) deve seguir estritamente o princípio da **Responsabilidade Única (SRP)** e a **Arquitetura Super-Modular**:

1. **Teto Máximo de Linhas por Arquivo:**
   * **Limite absoluto:** 400 a 500 linhas por arquivo.
   * Qualquer arquivo que se aproxime de **400 linhas** DEVE ser dividido em submódulos especializados coordenados por uma fachada (*Facade*) ou *Shell* leve (~30 a 100 linhas).
   * **Proibido:** Criar ou manter arquivos monolíticos.
2. **Backend (Python 3.12+ / FastAPI / Pydantic v2 / SQLite):**
   * **Motores Puros (`engine.py`):** Regras de negócio (montagem de circuito, progressão mensal, geração de plano por questionário) não acessam banco diretamente; recebem dados resolvidos e retornam objetos tipados.
   * **Repositórios (`repository.py`):** Isolam todas as queries SQL.
   * **Schemas (`schemas.py`):** DTOs Pydantic v2 com validação estrita.
   * **Testes (`pytest`):** Cobertura unitária para motores puros e testes de integração para rotas `/api/v1/*`.
3. **Frontend (HTML5 / CSS3 / Vanilla JS ES6+):**
   * Separação estrita entre estrutura (`partials/*.html`), estilos (`assets/css/`), mídia (`assets/svg/`, `assets/media/`), núcleo (`router.js`, `api-client.js`, `sync-manager.js`) e módulos de domínio (`assets/js/modules/`).
   * Zero CSS ou JS inline nos partials HTML.
   * Cronômetros devem usar delta de timestamp (`performance.now()`) para evitar atrasos em modo de economia de bateria no celular.

---

## 3. Estratégia de Dados: Offline-First + Sincronização (SQLite)

Para garantir que o treino nunca trave por falta de internet e que o usuário tenha a mesma experiência no celular e no navegador:

* **No Servidor (Oracle Ubuntu ARM64):** Banco **SQLite** (modo WAL ativado para concorrência) gerenciado pelo FastAPI, com backup automático e volume persistente no Docker.
* **No Cliente (Browser / Android):**
  * **Android (Capacitor):** SQLite local nativo (`@capacitor-community/sqlite`).
  * **Browser (PWA):** `IndexedDB` (ou `sql.js` / SQLite-WASM) + `Cache API` via Service Worker (`sw.js`).
* **Sincronização Inteligente (`sync-manager.js`):**
  * Toda sessão concluída, medida corporal ou alteração de configuração é gravada primeiro localmente com `uuid`, `updated_at` e flag `synced = false`.
  * Quando houver conexão disponível (`navigator.onLine`), o cliente envia a fila pendente para `/api/v1/sync/push` e puxa atualizações via `/api/v1/sync/pull` (resolução de conflito *Last-Write-Wins* por timestamp).

---

## 4. Plano de Negócios e Monetização (Estágio 2 — Pós-Testes)

* **Plano Free (Com Anúncios Não Intrusivos):**
  * Acesso ao treino guiado completo.
  * **Regra de Ouro de UX:** Anúncios são exibidos **exclusivamente durante os intervalos de descanso** (ex.: pausas de 30s a 45s entre exercícios e 90s entre voltas). Nunca interrompem a contagem ou a execução.
  * Implementação: AdMob (no Android/Capacitor) e slots leves de banner/card no componente `rest-ad-slot.js` na Web.
* **Plano Pro (R$ 9,90 / mês):**
  * Zero anúncios.
  * Acesso a todas as vozes e *moods* de Personal Trainers.
  * Sincronização ilimitada entre dispositivos, histórico completo de medidas e gráficos avançados.
  * Gateway previsto: Mercado Pago / Stripe (assinatura recorrente via webhook no backend).

---

## 5. Funcionalidades Planejadas por Domínio

### 5.1. Autenticação (Estágio 2)
* Login social com **Google OAuth2** (prioritário pela baixa fricção no Android).
* Cadastro alternativo via **E-mail + Senha** (hash Argon2/Bcrypt + JWT com Refresh Token) e/ou **Telefone (OTP via SMS/WhatsApp)**.
* Suporte a uso inicial como **Convidado (Guest)** com migração automática dos dados locais ao criar conta.

### 5.2. Questionário de Onboarding & Gerador Dinâmico de Planos (Estágio 3)
Evolução do questionário inicial para gerar treinos personalizados via motor puro (`plan_generator/engine.py`):
* **Entradas:** Objetivo (perder barriga, força, condicionamento, mobilidade), sexo, idade, peso, altura, nível atual, tempo disponível/frequência, equipamentos em casa e limitações/lesões (joelhos, lombar, ombros/punhos).
* **Saída:** Circuito seguro adaptado (ex.: sobrepeso ou dor no joelho bloqueia exercícios de alto impacto e ativa variações com cadeira/apoio elevado).

### 5.3. Medidas Corporais e Motor de Progressão (Estágio 1 e 2)
* **Medidas:** Registro periódico de peso (kg), circunferência abdominal (cm), IMC/relação cintura-altura e gráfico de evolução.
* **Progressão Automática (`progresso/engine.py`):** Coleta feedback rápido ao fim do treino (RPE / percepção de esforço: Fácil, Ideal, Pesado). Quando o usuário completa 3 semanas com esforço "Fácil", o sistema sugere evoluir (reduzir descanso, aumentar repetições ou trocar para variação mais difícil do exercício).

### 5.4. Personais com Vozes (Homem/Mulher) e Diferentes Moods (Estágio 3)
* **Personas:**
  * *Motivador / Energético* (ritmo animado e incentivo constante).
  * *Técnico / Didático* (foco em postura, respiração e detalhes anatômicos).
  * *Militar / Firme* (direto ao ponto, cobrança de ritmo).
  * *Calmo / Zen* (ideal para aquecimento, mobilidade e alongamento).
* **Arquitetura de Áudio:**
  * **Fase 1:** Web Speech API (PT-BR) + bipes Web Audio API.
  * **Fase 3:** Áudios pré-gerados por TTS Neural (ex.: **Piper TTS** rodando grátis no próprio ARM64, **Edge TTS**, ou **ElevenLabs** para pacotes premium) em formato `.ogg`/`.mp3` leve, baixados localmente junto com o circuito.

### 5.5. Vídeos de Demonstração com IA em Loop (Homem e Mulher) + Download Local (Estágio 3)
Para substituir ou complementar os SVGs por vídeos curtos em loop (3 a 6 segundos) com execução biomecânica rigorosa:

* **Desafio Técnico:** Modelos de texto-para-vídeo puros erram anatomia em exercícios específicos (como *Dead Bug* ou *Prancha nos Joelhos*).
* **Fluxo Recomendado para Precisão Estrita:**
  1. **Opção A (Mais fiel à biomecânica):** Gravar ou usar referência real de vídeo (Video-to-Video / Pose Control) -> aplicar transferência de personagem consistente (Homem / Mulher) via **Kling AI (Motion Brush / Elements)**, **Runway Gen-3/Gen-4 (Video-to-Video)** ou **Viggle AI / ComfyUI (AnimateDiff + ControlNet OpenPose)**.
  2. **Opção B (Controle 100% anatômico e custo zero de regeneração):** Animação 3D limpa (Blender + Mixamo / captura de movimento) renderizada com visual estilizado moderno para os dois avatares (homem e mulher).
* **Otimização e Download Local (Zero Tráfego Repetitivo no Oracle Cloud):**
  * Codificar cada exercício em loop perfeito sem áudio em **WebM (VP9/AV1)** ou **MP4 (H.264)** em resolução mobile (480x480 ou 540x540, 24fps), resultando em **300 KB a 700 KB por exercício** (~6 MB por circuito completo).
  * **Gerenciador de Pacote Offline (`media-cache.js`):** Ao selecionar um circuito (ex.: Treino A), o app baixa o pacote de vídeos + áudios daquele circuito uma única vez para o armazenamento local (Cache API / IndexedDB no browser ou filesystem no Android) e reproduz 100% offline.

---

## 6. Arquitetura de Diretórios Super-Modular

```text
calistenia-livre/
├── docs/
│   ├── CALISTENIA_LIVRE_CONTEXTO_E_ARQUITETURA.md
│   └── PROTOCOLO_CODIGO.md
├── legacy/
│   └── calistenia_personal_trainer.html          # Referência do MVP original
├── backend/
│   ├── app/
│   │   ├── main.py                               # Shell leve FastAPI + montagem de rotas/estáticos
│   │   ├── core/
│   │   │   ├── config.py                         # Settings (.env)
│   │   │   ├── database.py                       # SQLite WAL + inicialização de schemas
│   │   │   ├── security.py                       # JWT, hash de senha, Google OAuth (Estágio 2)
│   │   │   └── health.py                         # GET /api/v1/health
│   │   └── modules/
│   │       ├── exercicios/                       # Catálogo (18+ exercícios, erros, SVG/mídia)
│   │       │   ├── schema.sql
│   │       │   ├── seed_data.py
│   │       │   ├── schemas.py
│   │       │   ├── repository.py
│   │       │   └── router.py
│   │       ├── treinos/                          # Circuitos (Aquecimento, A, B, Alongamento)
│   │       │   ├── engine.py                     # Motor puro de montagem de circuito
│   │       │   ├── schemas.py
│   │       │   ├── repository.py
│   │       │   ├── service.py
│   │       │   └── router.py
│   │       ├── sessoes/                          # Histórico de treinos e sincronização
│   │       │   ├── schemas.py
│   │       │   ├── repository.py
│   │       │   ├── service.py
│   │       │   └── router.py
│   │       ├── progresso/                        # Peso, cintura abdominal e motor de progressão
│   │       │   ├── engine.py
│   │       │   ├── schemas.py
│   │       │   ├── repository.py
│   │       │   ├── service.py
│   │       │   └── router.py
│   │       ├── auth/                             # [Estágio 2] Google OAuth, Email, Telefone
│   │       ├── billing/                          # [Estágio 2] Plano Free vs Pro (R$ 9,90/mês)
│   │       └── plan_generator/                   # [Estágio 3] Questionário -> Plano dinâmico
│   └── tests/                                    # Suite Pytest espelhando os módulos
├── frontend/
│   ├── index.html                                # Shell leve + registro PWA
│   ├── manifest.webmanifest
│   ├── sw.js                                     # Service Worker (offline-first + cache de mídia)
│   ├── assets/
│   │   ├── css/
│   │   │   ├── tokens.css                        # Variáveis de tema (Dark/Light)
│   │   │   ├── layout.css                        # Estrutura mobile-first
│   │   │   └── components.css                    # Cards, ring timer, botões, modais
│   │   ├── svg/                                  # 18 arquivos .svg individuais extraídos do MVP
│   │   └── js/
│   │       ├── app.js                            # Orquestrador inicial leve
│   │       ├── cache-buster.js                   # Injeção ?v={mtime}
│   │       ├── router.js                         # Carregador assíncrono de partials
│   │       ├── api-client.js                     # Cliente HTTP /api/v1/*
│   │       ├── local-db.js                       # Persistência local (IndexedDB / SQLite bridge)
│   │       ├── sync-manager.js                   # Fila offline e sincronização com servidor
│   │       └── modules/
│   │           ├── audio-speech.js               # Voz PT-BR (Web Speech -> pacotes TTS)
│   │           ├── audio-beeps.js                # Web Audio API (bipes de tempo/contagem)
│   │           ├── timer-engine.js               # Cronômetro preciso (delta performance.now)
│   │           ├── wake-lock.js                  # Tela acesa no celular
│   │           ├── workout-runner.js             # Máquina de estados (PREP -> WORK -> REST)
│   │           ├── media-cache.js                # Download local de vídeos/áudios do circuito
│   │           ├── catalog-view.js               # Lista completa de exercícios
│   │           ├── tracker-view.js               # Rastreador semanal A/B
│   │           ├── progress-view.js              # Peso, medidas abdominais e gráfico
│   │           └── rest-ad-slot.js               # [Estágio 2] Anúncio exclusivo no descanso
│   └── partials/
│       ├── home.html
│       ├── workout.html
│       ├── catalog.html
│       ├── progress.html
│       └── settings.html
├── infra/
│   ├── Dockerfile                                # Multi-stage python:3.12-slim (linux/arm64)
│   └── docker-compose.yml                        # Uvicorn + volume persistente SQLite
├── requirements.txt
└── pytest.ini
```

---

## 7. Roadmap de Execução em Etapas (Para o PyCharm)

### Estágio 1 — Fundação Super-Modular, MVP Desmembrado e Infra ARM64 (Foco Atual)
* **Etapa 1.1 (Diagnóstico e Scaffold):** Ler `legacy/calistenia_personal_trainer.html`, mapear os 18 exercícios, SVGs e regras de áudio/tempo. Criar a árvore de diretórios, `requirements.txt`, `pytest.ini` e `docs/PROTOCOLO_CODIGO.md`.
* **Etapa 1.2 (Backend Core + Exercícios + Treinos):** Implementar SQLite WAL, seed dos 18 exercícios, motor puro de circuitos, endpoints `/api/v1/exercicios`, `/api/v1/treinos`, `/api/v1/sessoes`, `/api/v1/progresso` e testes com `pytest`.
* **Etapa 1.3 (Decomposição do Frontend):** Extrair CSS, partials HTML, os 18 SVGs e os módulos JS (`audio-speech`, `audio-beeps`, `timer-engine`, `wake-lock`, `workout-runner`, `local-db`) garantindo zero regressão em relação ao MVP.
* **Etapa 1.4 (Medidas, PWA e Docker ARM64):** Implementar tela de registro de peso e circunferência abdominal, `manifest.webmanifest`, `sw.js`, `Dockerfile` (`linux/arm64`) e `docker-compose.yml`. Validar teto de 400-500 linhas em todos os arquivos.

### Estágio 2 — Contas, Sincronização e Monetização (Pós-Testes)
* Implementar autenticação (Google OAuth2 + E-mail/Telefone) e migração de dados de convidado.
* Ativar `sync-manager.js` (upload automático do DB local para o servidor Oracle ARM64).
* Implementar `billing` (Free com anúncios no descanso vs. Pro R$ 9,90/mês) e empacotamento Android via Capacitor.

### Estágio 3 — Personalização Avançada, Vozes e Vídeos de IA
* Implementar módulo `plan_generator` baseado no questionário completo de perfil e limitações.
* Adicionar seletor de Personal Trainers (Homem/Mulher + Moods) com pacotes de áudio neural.
* Integrar reprodução em loop dos vídeos de exercícios (Homem/Mulher) com download local por circuito via `media-cache.js`.

---

## 8. Comando Inicial para o PyCharm

> **Ação imediata:** Inicie exclusivamente pela **Etapa 1.1**. Analise `legacy/calistenia_personal_trainer.html`, apresente o diagnóstico técnico e a estrutura inicial de arquivos que será criada, respeitando o limite de 400 a 500 linhas por arquivo, e aguarde minha confirmação antes de gerar o código da Etapa 1.2.