#!/usr/bin/env bash
# Rebuild index.html and per-item pages from artifacts/*/item.md.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
exec python3 "$ROOT/tools/generate.py"
