#!/bin/bash
# Opens a Terminal window in this repo and starts Claude Code with Remote Control,
# so /travel-process can be run from the Claude app on a phone.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODEL="${1:-opus}"
SESSION_NAME="${2:-REMOTE-travel}"

osascript <<OSA
tell application "Terminal"
    activate
    do script "cd \"$REPO_DIR\" && claude --remote-control \"$SESSION_NAME\" --model \"$MODEL\""
end tell
OSA
