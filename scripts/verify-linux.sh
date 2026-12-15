#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
#
# The Linux gate (M8): build + both selftests + cargo test, in one command.
# This is the Linux counterpart of scripts/verify.ps1.
#
#   ./scripts/verify-linux.sh              # full gate (needs a display for the engine host)
#   QT_QPA_PLATFORM=offscreen ./scripts/verify-linux.sh   # shell-only, headless
#
# The engine host is a Chromium process: its child processes need a real display (the DSH harness
# sandbox blocks them), so the engine selftest runs against $DISPLAY (or Xvfb) in the live session.
set -euo pipefail

cd "$(dirname "$0")/.."

# Rust lives in the workspace (gitignored .cargo/.rustup); the system has no rustup install.
if [[ -d ".cargo/bin" ]]; then
  export RUSTUP_HOME="${RUSTUP_HOME:-$PWD/.rustup}"
  export CARGO_HOME="${CARGO_HOME:-$PWD/.cargo}"
  export PATH="$CARGO_HOME/bin:$PATH"
fi

# The CEF binary distribution (gitignored cef/ directory), or CEF_ROOT from the environment.
CEF_ROOT="${CEF_ROOT:-$(ls -d cef/cef_binary_*_linux64* 2>/dev/null | head -1 || true)}"
if [[ -z "${CEF_ROOT}" ]]; then
  echo "error: no CEF linux64 distribution under cef/ — download and extract it first" >&2
  exit 2
fi

failures=0

echo "=== Antikolt Linux gate ==="
echo "CEF: ${CEF_ROOT}"

echo "--- build ---"
cmake -S . -B build -G Ninja -DANTIKOLT_CEF_ROOT="${CEF_ROOT}" -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build
echo "build=ok"

echo "--- cargo test ---"
cargo test --all || { echo "cargo_test=FAILED"; failures=$((failures + 1)); }

echo "--- shell selftest (offscreen) ---"
QT_QPA_PLATFORM=offscreen ./build/apps/desktop-shell/antikolt-shell --selftest || {
  echo "shell_selftest=FAILED"; failures=$((failures + 1)); }

echo "--- engine selftest ---"
# Software rendering: the hardware GPU path is measured separately (docs/HU/18-F0-JELENTES.md).
ANTIKOLT_ENGINE_DISABLE_GPU=1 ./build/apps/engine-host/antikolt-engine-host --selftest || {
  echo "engine_selftest=FAILED"; failures=$((failures + 1)); }

echo
if [[ ${failures} -eq 0 ]]; then
  echo "ALL CHECKS PASSED"
  exit 0
else
  echo "${failures} check(s) FAILED"
  exit 1
fi
