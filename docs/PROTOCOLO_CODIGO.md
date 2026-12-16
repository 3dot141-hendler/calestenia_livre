# Protocolo Obrigatório de Escrita de Código — Calistenia Livre

Este documento consolida a **Regra de Ouro** de engenharia do projeto, garantindo manutenibilidade, testabilidade e compatibilidade com execução offline-first (PWA / Android) e deploy em Oracle Cloud Ubuntu ARM64.

## 1. Princípio da Responsabilidade Única (SRP) e Teto de Linhas

* **Limite absoluto por arquivo:** **400 a 500 linhas** (para qualquer linguagem: Python, JavaScript, HTML, CSS ou SQL).
* **Meta operacional:** manter arquivos idealmente abaixo de **350 linhas**.
* Qualquer arquivo que se aproxime de **400 linhas** deve ser imediatamente dividido em submódulos especializados coordenados por uma fachada (*Facade*) ou *Shell* leve (~30 a 100 linhas).
* **Proibido:** criar ou manter arquivos monolíticos.

## 2. Backend (Python 3.12+ / FastAPI / Pydantic v2 / SQLite WAL)

* **Shell leve (`backend/app/main.py`):** apenas configura o FastAPI, lifecycle, CORS, middlewares, montagem de routers `/api/v1/*` e arquivos estáticos.
* **Motores Puros (`engine.py`):** toda regra de negócio (montagem de circuito, progressão, geração de planos) é pura — recebe dados resolvidos e retorna objetos tipados, sem acesso direto ao banco de dados.
* **Repositórios (`repository.py`):** isolam 100% das queries SQL e acesso ao SQLite.
* **Serviços (`service.py`):** orquestram repositórios e motores puros.
* **Schemas (`schemas.py`):** DTOs Pydantic v2 com validação estrita.
* **Banco SQLite:** sempre inicializado com `PRAGMA journal_mode=WAL` e `PRAGMA foreign_keys=ON`.
* **Testes (`pytest`):** testes unitários para motores puros e testes de integração (`TestClient`) para rotas `/api/v1/*`.
* **Qualidade:** compatibilidade verificada com `ruff` (target `py312` para espelhar `python:3.12-slim` ARM64).

## 3. Frontend (HTML5 / CSS3 / Vanilla JS ES6+)

* **Separação estrita:**
  * Estrutura em `frontend/index.html` (shell leve) e `frontend/partials/*.html`.
  * Estilos em `frontend/assets/css/` (`tokens.css`, `layout.css`, `components.css`, `workout.css`).
  * Ilustrações em arquivos individuais `frontend/assets/svg/*.svg`.
  * Núcleo em `frontend/assets/js/` (`app.js`, `router.js`, `api-client.js`, `local-db.js`).
  * Domínio em `frontend/assets/js/modules/`.
* **Zero CSS ou JS inline** nos arquivos HTML e partials.
* **Cronômetros:** devem obrigatoriamente usar delta de timestamp (`performance.now()`) para evitar atrasos/drift em modo de economia de bateria em celulares.
* **Cache-busting:** assets servidos com `?v={mtime}` injetado pelo servidor.
* **Offline-first:** funcionalidades essenciais do treino não podem travar caso a API esteja indisponível.

## 4. Checklist Antes de Concluir Qualquer Etapa

1. Nenhum arquivo de código ultrapassa 400–500 linhas.
2. `pytest` executa com 100% de aprovação.
3. `ruff check backend` sem erros.
4. Zero CSS/JS inline nos partials HTML.
5. Zero regressão nas funcionalidades validadas do MVP.
