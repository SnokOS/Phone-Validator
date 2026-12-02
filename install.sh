#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for py in python3 python; do
    if command -v "$py" >/dev/null 2>&1; then
        exec "$py" setup.py "$@"
    fi
done
echo "❌ لم يتم العثور على Python 3.10+" >&2
exit 1
