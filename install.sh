#!/usr/bin/env bash
set -euo pipefail

# --- Albert OCR Plugin Installer ---
# For Ubuntu 22.04/24.04, Linux Mint 21/22 and similar Debian-based distros.

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()  { echo -e "${GREEN}[INFO]${NC} $*"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $*"; }
error() { echo -e "${RED}[ERROR]${NC} $*"; exit 1; }

# -------------------------------------------------------
# 1. Check Albert
# -------------------------------------------------------
if ! command -v albert &>/dev/null; then
    warn "Albert is not installed."

    if command -v apt &>/dev/null; then
        read -rp "Install Albert now? [y/N] " answer
        if [[ "${answer,,}" == "y" ]]; then
            info "Adding Albert repository..."
            CODENAME=$(lsb_release -cs 2>/dev/null || echo "noble")

            # Map Linux Mint codenames to Ubuntu codenames
            case "$CODENAME" in
                wilma|xin|xia)  CODENAME="noble" ;;
                vera|victoria|virginia) CODENAME="jammy" ;;
            esac

            REPO_URL="http://download.opensuse.org/repositories/home:/manuelschneid3r/xUbuntu_${CODENAME^^}"
            # lowercase for actual URL
            REPO_URL="http://download.opensuse.org/repositories/home:/manuelschneid3r/xUbuntu_$(echo "$CODENAME" | tr '[:upper:]' '[:lower:]')"

            curl -fsSL "${REPO_URL}/Release.key" | \
                gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/home_manuelschneid3r.gpg >/dev/null

            echo "deb ${REPO_URL}/ /" | \
                sudo tee /etc/apt/sources.list.d/home:manuelschneid3r.list >/dev/null

            info "Installing Albert..."
            sudo apt update && sudo apt install -y albert
            info "Albert installed successfully."
        else
            error "Albert is required. Please install it first: https://albertlauncher.github.io/installing/"
        fi
    else
        error "Albert is required. Please install it first: https://albertlauncher.github.io/installing/"
    fi
fi

ALBERT_VERSION=$(albert --version 2>/dev/null | grep -oP '[\d.]+' || echo "unknown")
info "Albert ${ALBERT_VERSION} detected."

# -------------------------------------------------------
# 2. Install system dependencies
# -------------------------------------------------------
info "Installing system dependencies..."
sudo apt install -y tesseract-ocr tesseract-ocr-chi-sim maim slop xclip xdotool

# Verify tesseract
TESS_LANGS=$(tesseract --list-langs 2>&1 | tail -n +2 || true)
if echo "$TESS_LANGS" | grep -q "chi_sim" && echo "$TESS_LANGS" | grep -q "eng"; then
    info "Tesseract ready with Chinese + English support."
else
    warn "Tesseract language packs may be incomplete. OCR may not work for all languages."
fi

# -------------------------------------------------------
# 3. Install plugin
# -------------------------------------------------------
PLUGIN_DIR="$(cd "$(dirname "$0")" && pwd)"
TARGET_DIR="$HOME/.local/share/albert/python/plugins"
LINK_NAME="$TARGET_DIR/ocr"

info "Installing plugin from: $PLUGIN_DIR"

mkdir -p "$TARGET_DIR"

if [ -L "$LINK_NAME" ]; then
    CURRENT_TARGET=$(readlink -f "$LINK_NAME")
    if [ "$CURRENT_TARGET" = "$PLUGIN_DIR" ]; then
        info "Plugin symlink already exists and points to the correct location."
    else
        warn "Existing symlink points to $CURRENT_TARGET, updating..."
        ln -sfn "$PLUGIN_DIR" "$LINK_NAME"
        info "Symlink updated."
    fi
elif [ -e "$LINK_NAME" ]; then
    warn "$LINK_NAME exists but is not a symlink. Backing up..."
    mv "$LINK_NAME" "${LINK_NAME}.bak"
    ln -s "$PLUGIN_DIR" "$LINK_NAME"
    info "Plugin installed (backup saved as ${LINK_NAME}.bak)."
else
    ln -s "$PLUGIN_DIR" "$LINK_NAME"
    info "Plugin installed."
fi

# -------------------------------------------------------
# Done
# -------------------------------------------------------
echo ""
info "Installation complete!"
echo ""
echo "  Next steps:"
echo "    1. Open Albert Settings"
echo "    2. Go to Plugins"
echo "    3. Find and enable 'OCR'"
echo "    4. Press Alt+Space, type 'ocr' to use"
echo ""
echo "  Configure language in plugin settings (default: chi_sim+eng)"
echo ""
