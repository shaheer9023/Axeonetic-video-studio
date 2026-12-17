#!/usr/bin/env bash
# Safe, transparent 1-command installer for video-studio-skill (MIT License)
# Zero sudo, zero telemetry, zero remote pipe execution.
#
# Usage:
#   ./install.sh                         # Installs for Antigravity + Claude Code + Cursor + Codex (where dirs exist, or Antigravity default)
#   ./install.sh --target claude         # Install only to ~/.claude/skills/video-studio
#   ./install.sh --target antigravity    # Install only to ~/.gemini/config/skills/video-studio
#   ./install.sh --target codex          # Install only to ~/.codex/skills/video-studio
#   ./install.sh --target all            # Install to all supported agent skill directories
#   ./install.sh --with-upstream         # Also clone Apache-2.0 upstream modules (rea-video & video-shotcraft)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="auto"
WITH_UPSTREAM=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="${2:-auto}"; shift 2 ;;
    --with-upstream) WITH_UPSTREAM=1; shift ;;
    -h|--help)
      sed -n '2,12p' "$0"
      exit 0
      ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

install_to() {
  local dest="$1/video-studio"
  mkdir -p "$dest/templates"
  cp "$SCRIPT_DIR/SKILL.md" "$dest/SKILL.md"
  cp -R "$SCRIPT_DIR/templates/." "$dest/templates/"
  echo "  [+] Installed video-studio -> $dest"

  if [[ "$WITH_UPSTREAM" -eq 1 ]]; then
    mkdir -p "$dest/modules"
    local tmp_dir
    tmp_dir="$(mktemp -d)"
    trap 'rm -rf "$tmp_dir"' RETURN

    echo "  [*] Fetching upstream Apache-2.0 module: JuneYaooo/rea-video..."
    git clone --depth 1 https://github.com/JuneYaooo/rea-video.git "$tmp_dir/rea-video" >/dev/null 2>&1
    rm -rf "$dest/modules/rea-video"
    cp -R "$tmp_dir/rea-video/skills/rea-video" "$dest/modules/rea-video"
    if command -v uv >/dev/null 2>&1; then
      echo "  [*] Installing rea-video CLI via uv tool..."
      uv tool install --force "$tmp_dir/rea-video" >/dev/null 2>&1 || true
    fi

    echo "  [*] Fetching upstream Apache-2.0 module: Vincentwei1021/video-shotcraft..."
    git clone --depth 1 https://github.com/Vincentwei1021/video-shotcraft.git "$tmp_dir/video-shotcraft" >/dev/null 2>&1
    rm -rf "$dest/modules/video-shotcraft"
    mkdir -p "$dest/modules/video-shotcraft"
    for item in SKILL.md references shot-polish template assets demos; do
      [[ -e "$tmp_dir/video-shotcraft/$item" ]] && cp -R "$tmp_dir/video-shotcraft/$item" "$dest/modules/video-shotcraft/"
    done
    echo "  [+] Upstream modules installed into $dest/modules/"
  fi
}

echo "=== Installing video-studio-skill ==="
case "$TARGET" in
  antigravity) install_to "$HOME/.gemini/config/skills" ;;
  claude)      install_to "$HOME/.claude/skills" ;;
  codex)       install_to "$HOME/.codex/skills" ;;
  cursor)      install_to "$HOME/.cursor/skills" ;;
  all)
    install_to "$HOME/.gemini/config/skills"
    install_to "$HOME/.claude/skills"
    install_to "$HOME/.codex/skills"
    install_to "$HOME/.cursor/skills"
    ;;
  auto)
    found=0
    for base in "$HOME/.gemini/config" "$HOME/.claude" "$HOME/.codex" "$HOME/.cursor"; do
      if [[ -d "$base" ]]; then
        install_to "$base/skills"
        found=1
      fi
    done
    if [[ "$found" -eq 0 ]]; then
      install_to "$HOME/.claude/skills"
    fi
    ;;
  *) echo "Invalid --target '$TARGET' (use: auto|antigravity|claude|codex|cursor|all)" >&2; exit 1 ;;
esac

echo ""
echo "Done! In any new agent chat, just say: \"use video-studio ...\""
