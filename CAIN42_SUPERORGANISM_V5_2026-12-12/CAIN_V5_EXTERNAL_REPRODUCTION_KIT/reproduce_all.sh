#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
export PYTHONPATH="$ROOT_DIR"
python3 "$ROOT_DIR/src/cain_meta_evo_v5/phase0_v4_forensic_audit.py"
python3 "$ROOT_DIR/src/cain_meta_evo_v5/phase_rsi_ho5_confirmatory.py" confirm
python3 "$ROOT_DIR/src/cain_meta_evo_v5/phase_rsi_elc5_8gen_confirmatory.py"
python3 "$ROOT_DIR/src/cain_meta_evo_v5/phase_synergy3_memory5_scientist5.py"
