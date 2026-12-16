CREATE TABLE IF NOT EXISTS exercicios (
  id TEXT PRIMARY KEY,
  block_key TEXT NOT NULL CHECK (block_key IN ('warmup', 'circuitA', 'circuitB', 'cooldown')),
  block_name TEXT NOT NULL,
  sort_order INTEGER NOT NULL,
  name TEXT NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('time', 'reps')),
  duration INTEGER,
  duration_key TEXT,
  reps INTEGER,
  unilateral INTEGER NOT NULL DEFAULT 0,
  side_label_json TEXT,
  target_label TEXT NOT NULL,
  execution TEXT NOT NULL,
  breathing TEXT NOT NULL,
  errors TEXT NOT NULL,
  prep_speech TEXT NOT NULL,
  mid_cue TEXT,
  splits_json TEXT,
  svg_path TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_exercicios_block_order
  ON exercicios (block_key, sort_order);
