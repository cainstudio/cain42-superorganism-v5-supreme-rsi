#!/usr/bin/env bash
set -euo pipefail
PKG_DIR="$(cd "$(dirname "$0")/.." && pwd)"
python3 -I "$PKG_DIR/verify_superorganism_v5_offline.py" "$PKG_DIR"
