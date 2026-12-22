#!/usr/bin/env bash
set -e

REPO="https://github.com/LupuBuciDeFier/bot-host.git"
DIR="bot-host"

if [ ! -d "$DIR/.git" ]; then
  git clone "$REPO" "$DIR"
fi

cd "$DIR"
git pull --ff-only origin main

python3 -m venv .venv 2>/dev/null || true
source .venv/bin/activate
pip install -q -r requirements.txt

exec python bot.py
