#!/usr/bin/env bash
set -euo pipefail
OUT="${1:?usage: run_audit.sh before|after}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DST="$ROOT/reports/$OUT"
for t in bandit semgrep pip-audit cyclonedx-py gitleaks; do
  command -v "$t" >/dev/null || { echo "не знайдено інструмент: $t" >&2; exit 1; }
done
mkdir -p "$DST"
rm -f "$DST"/*.json "$DST"/*.txt

bandit -r "$ROOT/target" -q -f json -o "$DST/bandit.json" || true
bandit -r "$ROOT/target" -q -f txt -o "$DST/bandit.txt" || true
semgrep --metrics=off --config "$ROOT/audit/rules" "$ROOT/target" -q --json -o "$DST/semgrep.json"
pip-audit -r "$ROOT/target/requirements.txt" -f json -o "$DST/pip-audit.json" || true
cyclonedx-py requirements "$ROOT/target/requirements.txt" -o "$DST/sbom.json"
gitleaks dir "$ROOT/target" --no-banner --exit-code 0 -f json -r "$DST/gitleaks.json"

python3 "$ROOT/audit/summary.py" "$DST"
