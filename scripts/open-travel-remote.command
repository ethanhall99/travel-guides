#!/bin/bash
# Double-click in Finder to start the remote travel session.
exec "$(cd "$(dirname "$0")" && pwd)/open-claude-remote.sh" "opus" "REMOTE-travel"
