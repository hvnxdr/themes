#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

install_dir() {
  local src="$1"
  local dst="$2"
  if [[ -d "$src" ]]; then
    mkdir -p "$dst"
    cp -v "$src"/* "$dst"/
  fi
}

install_dir "$ROOT/t3code" "$HOME/.t3/userdata/themes"
install_dir "$ROOT/vicinae" "$HOME/.local/share/vicinae/themes"
install_dir "$ROOT/ghostty" "$HOME/.config/ghostty/themes"
