#!/usr/bin/env bash
# Seeds the run's empty workspace with fixture files. Needs --scaffold.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for f in kubernetes-draft.md; do cp "$here/../fixtures/$f" .; done
