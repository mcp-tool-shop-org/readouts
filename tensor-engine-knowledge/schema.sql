-- tensor-engine-knowledge :: schema
-- A long-lived, wave-appended knowledge base of TENSOR / INFERENCE / TRAINING ENGINES
-- (the software frameworks that run and train AI models — NOT the models themselves;
-- those live in the sibling model-knowledge KB). It records what each engine is, what
-- it's best at, the formats it runs, whether it's Blackwell/Windows-ready, how it's
-- licensed, how it fits this rig, and the source backing every claim.
--
-- One SQLite file; the "cluster" is the linked-table graph:
--   waves -> engines -> {engine_purposes -> purposes, sources} ; categories ; config_recipes
-- Every fact carries a wave_id (provenance) and engines/sources carry a verified flag
-- (the study-swarm EXTERNAL_VERIFIER stage writes it). New waves append; nothing is overwritten.

PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT
);

-- One row per study-swarm wave.
CREATE TABLE IF NOT EXISTS waves (
  id              INTEGER PRIMARY KEY,
  wave_number     INTEGER NOT NULL UNIQUE,
  title           TEXT NOT NULL,
  dispatched_date TEXT NOT NULL,          -- ISO date, passed in (workflows have no clock)
  domain_scope    TEXT,
  agent_count     INTEGER,
  verifier_note   TEXT,                    -- how citations were verified this wave
  status          TEXT DEFAULT 'synthesized',
  dispatch_path   TEXT,
  notes           TEXT
);

CREATE TABLE IF NOT EXISTS categories (
  id          INTEGER PRIMARY KEY,
  slug        TEXT UNIQUE NOT NULL,
  name        TEXT NOT NULL,
  description TEXT,
  sort        INTEGER DEFAULT 0
);

-- Every engine + how it runs, what it runs, how it's licensed, and how it fits this rig.
CREATE TABLE IF NOT EXISTS engines (
  id                 INTEGER PRIMARY KEY,
  slug               TEXT UNIQUE NOT NULL,
  name               TEXT NOT NULL,
  category_id        INTEGER REFERENCES categories(id),
  engine_type        TEXT,                 -- inference-server|runtime|kernel-lib|quant-format|quant-tool|training-framework|serving-layer|compiler
  developer          TEXT,
  language           TEXT,                 -- primary implementation language(s)
  latest_version     TEXT,
  release_date       TEXT,
  license            TEXT,
  commercial_use     TEXT,                 -- yes|no|conditional|unknown
  commercial_notes   TEXT,
  maturity_tier      TEXT,                 -- production|mature|stable|experimental|legacy|avoid
  platforms          TEXT,                 -- windows|linux|macos (combos)
  accelerators       TEXT,                 -- cuda|rocm|metal|cpu|vulkan|xpu
  model_formats      TEXT,                 -- gguf|safetensors|gptq|awq|exl2|exl3|fp8|nvfp4 (loads/produces)
  blackwell_ready    INTEGER,              -- 0/1/null : runs on RTX 5090 / sm_120 / CUDA 12.8+ on Windows today
  optimization_for   TEXT,                 -- throughput|latency|memory|flexibility|portability
  multi_gpu          TEXT,                 -- none|tensor-parallel|pipeline-parallel|data-parallel|fsdp|zero
  speed_note         TEXT,
  repo_url           TEXT,
  status             TEXT,                 -- recommended|runner-up|situational|legacy|avoid
  rig_fit            INTEGER,              -- 0-5 fit for THE rig (RTX 5090 / Blackwell / Windows / 32 GB VRAM + 64 GB RAM)
  studio_fit         INTEGER,              -- 0-5 fit for the local single-user studio workload (vs datacenter-only)
  download_priority  INTEGER,              -- lower = install first (derived from status + maturity)
  summary            TEXT,
  verified           INTEGER DEFAULT 0,    -- external verifier confirmed existence/license/specs
  verify_note        TEXT,
  wave_id            INTEGER REFERENCES waves(id),
  created_date       TEXT
);

CREATE TABLE IF NOT EXISTS purposes (
  id          INTEGER PRIMARY KEY,
  slug        TEXT UNIQUE NOT NULL,
  name        TEXT NOT NULL,
  category_id INTEGER REFERENCES categories(id),
  description TEXT
);

-- "best engine for what" matrix (many-to-many)
CREATE TABLE IF NOT EXISTS engine_purposes (
  engine_id  INTEGER NOT NULL REFERENCES engines(id) ON DELETE CASCADE,
  purpose_id INTEGER NOT NULL REFERENCES purposes(id) ON DELETE CASCADE,
  fitness    INTEGER,                      -- 0-5
  rank       INTEGER,                      -- 1 = best-in-class for this purpose
  use_tag    TEXT,                         -- nvidia|windows|local|server|training|reference
  note       TEXT,
  PRIMARY KEY (engine_id, purpose_id)
);

-- citation / evidence trail (study-swarm sourcing standard)
CREATE TABLE IF NOT EXISTS sources (
  id                INTEGER PRIMARY KEY,
  engine_id         INTEGER REFERENCES engines(id) ON DELETE CASCADE,
  subject           TEXT,                  -- when not tied to an engine row
  kind              TEXT,                  -- repo|docs|release-notes|benchmark|model-card|article|community
  title             TEXT,
  url               TEXT NOT NULL,
  claim             TEXT,                  -- one-sentence finding this source backs
  retrieved_date    TEXT,
  verified          INTEGER DEFAULT 0,     -- retrieval oracle confirmed it resolves
  finding_supported INTEGER,              -- groundedness: source actually states the claim
  verifier_note     TEXT,
  wave_id           INTEGER REFERENCES waves(id)
);

-- the "how to configure / optimize PROPERLY" companion (parallels comfy custom_nodes/workflows):
-- named, sourced config recipes, optional tools/resources.
CREATE TABLE IF NOT EXISTS config_recipes (
  id          INTEGER PRIMARY KEY,
  slug        TEXT UNIQUE,
  name        TEXT NOT NULL,
  category_id INTEGER REFERENCES categories(id),
  engine_id   INTEGER REFERENCES engines(id),   -- optional link to an engine
  kind        TEXT,                              -- recipe|tool|resource
  url         TEXT,
  body        TEXT,                              -- the recipe / note text
  wave_id     INTEGER REFERENCES waves(id)
);

-- full-text search over engines (matches model-knowledge's FTS5 convention)
CREATE VIRTUAL TABLE IF NOT EXISTS engines_fts USING fts5(
  slug, name, engine_type, summary, best_for, license, category, model_formats
);

CREATE INDEX IF NOT EXISTS idx_engines_category ON engines(category_id);
CREATE INDEX IF NOT EXISTS idx_engines_status   ON engines(status);
CREATE INDEX IF NOT EXISTS idx_sources_engine   ON sources(engine_id);
CREATE INDEX IF NOT EXISTS idx_ep_purpose       ON engine_purposes(purpose_id);
CREATE INDEX IF NOT EXISTS idx_recipes_category ON config_recipes(category_id);

-- convenience views ----------------------------------------------------------
CREATE VIEW IF NOT EXISTS v_recommended AS
  SELECT c.name AS category, e.download_priority AS dl, e.name, e.engine_type,
         e.status, e.maturity_tier, e.license, e.commercial_use,
         e.blackwell_ready AS bw, e.platforms, e.rig_fit AS rig, e.studio_fit AS studio,
         e.verified, e.repo_url
  FROM engines e JOIN categories c ON c.id = e.category_id
  WHERE e.status IN ('recommended', 'runner-up')
  ORDER BY c.sort, e.download_priority, e.name;

CREATE VIEW IF NOT EXISTS v_best_for AS
  SELECT p.name AS purpose, e.name AS engine, ep.rank, ep.fitness, ep.use_tag,
         e.commercial_use, e.blackwell_ready AS bw, e.rig_fit AS rig, e.verified
  FROM engine_purposes ep
  JOIN engines e   ON e.id = ep.engine_id
  JOIN purposes p  ON p.id = ep.purpose_id
  ORDER BY p.name, ep.rank, ep.fitness DESC;

-- seed the wave-1 lanes -------------------------------------------------------
INSERT OR IGNORE INTO categories(slug, name, description, sort) VALUES
  ('llm-inference',       'LLM inference engines',             'Engines that load and run text/code/reasoning LLMs locally',                       10),
  ('llm-serving',         'Serving, batching & routing',       'Production serving / batching / routing / multi-model + embedding & reranker servers', 20),
  ('quantization',        'Quantization frameworks & formats', 'Quant algorithms, tools, and weight formats (GGUF/GPTQ/AWQ/EXL/FP8/FP4)',           30),
  ('attention-kernels',   'Attention backends & GPU kernels',  'FlashAttention/SageAttention/FlashInfer + attention & quantized-GEMM kernel libs',  40),
  ('training',            'Training & fine-tuning engines',    'Full / LoRA / QLoRA / RLHF / DPO training frameworks',                              50),
  ('diffusion-engines',   'Diffusion inference engines',       'Image/video diffusion runtimes & accelerators (the engine layer, not the models)', 60),
  ('runtime-foundations', 'Foundational runtimes & compilers', 'PyTorch/JAX/ONNX/TensorRT/MLX/ggml/Triton — what every other engine sits on',      70),
  ('structured-output',   'Structured output & constrained decoding', 'Grammar/JSON/tool-call engines that force LLMs to emit reliable structured output', 25),
  ('speech-engines',      'Speech engines (ASR / TTS runtimes)',      'Local speech-to-text & text-to-speech inference runtimes (the engine layer, not the models)', 55),
  ('profiling-bench',     'Profiling, benchmarking & observability',  'Tools to measure throughput / latency / VRAM and observe engines on this rig',  80);

-- ============================================================================
-- Typed recipe layer (engine-room knowledge side)
-- Folded from recipes/recipes.schema.sql into this single idempotent schema.
-- ============================================================================

-- The spine: one row per recipe. Polymorphic over recipe_kind.
CREATE TABLE IF NOT EXISTS recipes (
  id            INTEGER PRIMARY KEY,
  slug          TEXT UNIQUE NOT NULL,
  name          TEXT NOT NULL,
  engine_slug   TEXT,                 -- the primary engine this recipe concerns (-> engines.slug); NULL for cross-engine modifiers
  category_id   INTEGER REFERENCES categories(id),
  -- THE polymorphism (heterogeneity breaks #1/#2). Not everything serves a port.
  recipe_kind   TEXT NOT NULL CHECK (recipe_kind IN
                  ('launchable-server','batch-producer','modifier','router-fleet')),
  -- the pluggable executor provider; NULL for 'modifier' (inherits its target's backend)
  backend_kind  TEXT CHECK (backend_kind IS NULL OR backend_kind IN
                  ('native-win-compile','wsl2-docker','portable-bundle','venv',
                   'onnx-compile','python-proxy','raw-cmd')),
  -- the measured axis is PER-RECIPE, not hard-coded tok/s (break #2)
  measured_axis TEXT CHECK (measured_axis IS NULL OR measured_axis IN
                  ('tok_s','it_s','s_per_img','perplexity','bits_per_weight','wer',
                   'build_wall_clock','delta_pct','none')),
  toolchain_ref TEXT,                 -- shared toolchain profile (e.g. cuda-12.8-sm120); EasyBuild-style reuse
  summary       TEXT,                 -- one-line human summary
  body          TEXT,                 -- the prose recipe (migrated from config_recipes.body; human-readable source of truth)
  -- knowledge-quality signals (config_recipes has neither today)
  verified            INTEGER DEFAULT 0,   -- groundedness verifier confirmed the prose matches a source
  verify_note         TEXT,
  resolvable_ok       INTEGER,             -- resolvability floor: do ALL pinned artifacts still resolve? (NULL=unchecked)
  resolvable_checked  TEXT,                -- ISO date of last resolvability check
  executable          INTEGER DEFAULT 1,   -- 1 = a provisionable engine recipe; 0 = receipt/reference (not provisioned by engine-room)
  wave_id       INTEGER REFERENCES waves(id),
  created_date  TEXT
);

-- Relationships to OTHER recipes/artifacts. Answers the modifier + cross-recipe-dep breaks.
CREATE TABLE IF NOT EXISTS recipe_targets (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  relation    TEXT NOT NULL CHECK (relation IN ('modifies','depends_on','produces')),
  target_slug TEXT NOT NULL,          -- base recipe slug (modifies) | upstream recipe slug (depends_on) | artifact kind (produces: 'gguf','nvfp4-checkpoint','lora','trt-engine')
  start_order INTEGER,                -- for depends_on: bring-up order in a router/proxy stack
  note        TEXT
);

-- Typed variant axes (Spack variants). Expand to many concrete builds.
CREATE TABLE IF NOT EXISTS recipe_variants (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  name        TEXT NOT NULL,          -- e.g. 'cuda','quant','attn'
  values_csv  TEXT,                   -- allowed values, comma-separated
  default_val TEXT,
  multi       INTEGER DEFAULT 0,      -- may select more than one?
  description TEXT
);

-- Two-tier params (Ansible defaults vs vars).
CREATE TABLE IF NOT EXISTS recipe_params (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  tier        TEXT NOT NULL CHECK (tier IN ('default','locked')),  -- default=user-flippable, locked=protect the measured stack
  key         TEXT NOT NULL,
  value       TEXT,
  note        TEXT
);

-- Constraints AS DATA, not prose. Includes cross-artifact equality + defect floors.
CREATE TABLE IF NOT EXISTS recipe_constraints (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  ctype       TEXT NOT NULL CHECK (ctype IN
                ('capability','requires_when','conflicts_when','abi_equal','defect_floor')),
  expr        TEXT NOT NULL,          -- 'gpu_arch>=sm_120' | 'cuda==12.8' | 'wheel.torch_abi==env.torch_abi' | 'wsl2>=2.7.0'
  reason      TEXT                    -- human 'why' — distinguish capability-floor from known-defect-floor
);

-- The phased lifecycle / setup steps, with platform selectors + idempotence guards.
CREATE TABLE IF NOT EXISTS recipe_steps (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  phase       TEXT NOT NULL CHECK (phase IN ('prepare','configure','activate','measure','teardown')),
  seq         INTEGER NOT NULL,
  selector    TEXT,                   -- when-expr: 'wsl2' | 'native_win' | 'docker' | 'portable' | NULL (always)
  cmd         TEXT NOT NULL,
  creates     TEXT,                   -- idempotence guard (path/sentinel) — executor must CONTENT-verify, not just exist-check
  removes     TEXT
);

-- The measured-baseline TARGET. Keyed by MODEL + context (break #3) and a COMPAT BAND (drift).
CREATE TABLE IF NOT EXISTS recipe_baselines (
  id            INTEGER PRIMARY KEY,
  recipe_id     INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  model_name    TEXT,                 -- NULL only for genuinely model-independent recipes (rare)
  model_quant   TEXT,
  model_sha     TEXT,                 -- pin the exact weights when known
  context_len   INTEGER,
  axis          TEXT NOT NULL,        -- tok_s | s_per_img | it_s | perplexity | bits_per_weight | wer | delta_pct ...
  bound_dir     TEXT CHECK (bound_dir IN ('lower','upper')),  -- tok/s=lower; s_per_img/VRAM/temp=upper
  value         REAL,
  unit          TEXT,
  vram_peak_gb  REAL,                 -- upper-bound (must hold in 32 GB)
  temp_peak_c   REAL,                 -- upper-bound
  power_peak_w  REAL,                 -- upper-bound
  samples       INTEGER,
  threshold_model TEXT CHECK (threshold_model IN ('static-floor','t-test')),
  compat_band   TEXT,                 -- semantic band the measurement holds across: 'driver>=R570; cuda_toolkit==12.8; sm_120; os=native-win'
  measured_date TEXT,
  measured_note TEXT,
  verified      INTEGER DEFAULT 0
);

-- Per-modality correctness gate spec (diffusion/speech break). The golden, declared.
CREATE TABLE IF NOT EXISTS recipe_golden (
  id          INTEGER PRIMARY KEY,
  recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  modality    TEXT NOT NULL CHECK (modality IN
                ('numeric','perceptual','wer','audio-fingerprint','file-hash')),
  spec_json   TEXT,                   -- {"prompt":"2+2=","n_tokens":4,"atol":1e-2} | {"seed":42,"metric":"ssim","threshold":0.97}
  golden_ref  TEXT,                   -- path/hash of the human-blessed reference (NEVER auto-overwritten)
  note        TEXT
);

-- Declared compensators (the no-skip standard, at the KNOWLEDGE level). Execution is action-side.
CREATE TABLE IF NOT EXISTS recipe_compensators (
  id            INTEGER PRIMARY KEY,
  recipe_id     INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  step          TEXT NOT NULL,        -- the irreversible op this undoes
  undo_cmd      TEXT,                 -- the named undo (NULL allowed ONLY when compensatable='non-compensatable')
  post_state    TEXT,                 -- HONEST post-rollback state ('my entry removed IF value unchanged; else halt-and-ask')
  owner         TEXT,                 -- executor-module | human
  compensatable TEXT NOT NULL CHECK (compensatable IN ('auto','human-gated','non-compensatable')),
  note          TEXT
);

-- The pins the RESOLVABILITY floor checks; bridges knowledge<->action. (dead-cu128-URL break)
CREATE TABLE IF NOT EXISTS recipe_artifacts (
  id            INTEGER PRIMARY KEY,
  recipe_id     INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  kind          TEXT CHECK (kind IN ('wheel','docker-image','git-ref','archive','release-asset','model-weights')),
  ref           TEXT NOT NULL,        -- URL | image@sha256 | git url+ref
  sha256        TEXT,
  store_expect  TEXT CHECK (store_expect IN ('index','mirror','local-vendored')),  -- only mirror/local-vendored count as reproducible
  abi_tuple     TEXT,                 -- python_abi / torch_build_tag / cuda_tag — for abi_equal constraints
  resolvable_ok INTEGER,              -- last resolvability probe (HEAD / manifest-inspect / pip-dry-run)
  checked_date  TEXT,
  note          TEXT
);

-- Cross-KB seam: a recipe (esp. a training batch-producer) -> training-knowledge technique(s).
CREATE TABLE IF NOT EXISTS recipe_techniques (
  id             INTEGER PRIMARY KEY,
  recipe_id      INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
  kb             TEXT NOT NULL DEFAULT 'training-knowledge',
  technique_slug TEXT NOT NULL,        -- -> training-knowledge techniques.slug (the forward ref's source of truth)
  technique_name TEXT,                 -- denormalized for display
  technique_cat  TEXT,                 -- the KB#4 lane (peft-methods / diffusion-sdxl-lora / ...)
  note           TEXT
);
CREATE INDEX IF NOT EXISTS idx_rtech_recipe ON recipe_techniques(recipe_id);

CREATE INDEX IF NOT EXISTS idx_recipes_engine    ON recipes(engine_slug);
CREATE INDEX IF NOT EXISTS idx_recipes_kind      ON recipes(recipe_kind);
CREATE INDEX IF NOT EXISTS idx_rtargets_recipe   ON recipe_targets(recipe_id);
CREATE INDEX IF NOT EXISTS idx_rbaselines_recipe ON recipe_baselines(recipe_id);
CREATE INDEX IF NOT EXISTS idx_rartifacts_recipe ON recipe_artifacts(recipe_id);

-- Convenience view: a recipe's headline (kind, backend, axis, baseline + pin counts, resolvability)
CREATE VIEW IF NOT EXISTS v_recipes AS
  SELECT r.slug, r.name, r.recipe_kind, r.backend_kind, r.measured_axis,
         r.engine_slug, r.verified, r.resolvable_ok,
         (SELECT COUNT(*) FROM recipe_baselines b WHERE b.recipe_id=r.id) AS n_baselines,
         (SELECT COUNT(*) FROM recipe_artifacts  a WHERE a.recipe_id=r.id) AS n_pins
  FROM recipes r;
