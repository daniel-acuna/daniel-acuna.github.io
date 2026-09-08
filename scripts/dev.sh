#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [ ! -x .venv/bin/python ]; then
  echo 'Run the setup commands in README.md to create the Python environment.' >&2
  exit 1
fi
.venv/bin/python scripts/build_paper_pages.py
.venv/bin/python scripts/watch_cv.py &
cv_watch_pid=$!
trap 'kill "$cv_watch_pid" 2>/dev/null || true' EXIT INT TERM
BUNDLE_PATH=vendor/bundle bundle exec jekyll serve --host 127.0.0.1 --port 4000
