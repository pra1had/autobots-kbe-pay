# ABOUTME: Path constants for the processing_unit pipeline.
# ABOUTME: All paths are derived from config_dir (sourced from .env via settings).

from autobots_kbe_pay.common.configs.settings import get_settings

# ---------------------------------------------------------------------------
# Base path - single source of truth from .env
# ---------------------------------------------------------------------------
_settings = get_settings()
KB_PATH: str = _settings.dynagent_config_root_dir

# ---------------------------------------------------------------------------
# Output directory components
# ---------------------------------------------------------------------------
OEPY_DOCS_DIR = "oepy-docs"
AGENTIC_GENERATOR_META_DIR = "agentic-generator-meta"
KG_NODE_META_DIR = "kg-node-meta"

# ---------------------------------------------------------------------------
# Derived output paths (relative to file-server root)
# ---------------------------------------------------------------------------
EXTRACTION_GUIDE_DIR = f"{KB_PATH}/{OEPY_DOCS_DIR}/{AGENTIC_GENERATOR_META_DIR}"
EXTRACTION_GUIDE_FILE = "node-kg-extraction-guide.md"
EXTRACTION_GUIDE_PATH = f"{EXTRACTION_GUIDE_DIR}/{EXTRACTION_GUIDE_FILE}"

NODE_META_DIR = f"{KB_PATH}/{OEPY_DOCS_DIR}/{AGENTIC_GENERATOR_META_DIR}/{KG_NODE_META_DIR}"

# ---------------------------------------------------------------------------
# Agent names
# ---------------------------------------------------------------------------
SCHEMA_PROCESSOR_AGENT = "schema_processor"
NODE_KG_EXTRACTION_AGENT = "node_kg_extraction"
