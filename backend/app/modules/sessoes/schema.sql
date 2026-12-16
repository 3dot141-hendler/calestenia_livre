CREATE TABLE IF NOT EXISTS sessoes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  client_uuid TEXT UNIQUE,
  mode TEXT NOT NULL,
  session_tag TEXT NOT NULL,
  duration_seconds INTEGER NOT NULL CHECK (duration_seconds >= 1),
  completed_exercises INTEGER NOT NULL CHECK (completed_exercises >= 0),
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sessoes_created_at
  ON sessoes (created_at DESC);
