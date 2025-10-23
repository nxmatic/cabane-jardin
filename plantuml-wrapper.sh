#!/bin/bash
# Wrapper PlantUML pour VS Code
SCRIPT_DIR="$(dirname "${BASH_SOURCE[0]}")"
export PATH="$SCRIPT_DIR/.flox/run/aarch64-darwin.cabane.dev/bin:$PATH"
exec plantuml "$@"