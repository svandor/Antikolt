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

echo "--- core service (release) ---"
cargo build --release --locked -p antikolt-core-service || {
  echo "core_build=FAILED"; failures=$((failures + 1)); }

echo "--- shell selftest (offscreen) ---"
QT_QPA_PLATFORM=offscreen ./build/apps/desktop-shell/antikolt-shell --selftest || {
  echo "shell_selftest=FAILED"; failures=$((failures + 1)); }

echo "--- engine selftest ---"
# Software rendering: the hardware GPU path is measured separately (docs/HU/18-F0-JELENTES.md).
ANTIKOLT_ENGINE_DISABLE_GPU=1 ./build/apps/engine-host/antikolt-engine-host --selftest || {
  echo "engine_selftest=FAILED"; failures=$((failures + 1)); }

echo "--- theme test (seven themes, grid follows the toolbar) ---"
# Isolated HOME: the test reads/writes QSettings and a CEF profile, and the gate must not touch the
# maintainer's real profile (or collide with a running instance's core/engine data).
theme_home="$(mktemp -d)"
mkdir -p "$theme_home"
HOME="$theme_home" ANTIKOLT_ENGINE_DISABLE_GPU=1 timeout 300 \
  ./build/apps/desktop-shell/antikolt-shell --themetest \
  "$PWD/build/apps/engine-host/antikolt-engine-host" || {
  echo "theme_test=FAILED"; failures=$((failures + 1)); }
rm -rf "$theme_home"

echo "--- installed layout (staged cmake --install) ---"
# The first RPM shipped without home/ and without the core, so the installed shell opened about:blank
# (S170). This stage is the gate for that: install into a throwaway prefix, run the installed shell from
# a neutral directory with no ANTIKOLT_* overrides, and require it to find both its grid and its core.
staging="$(mktemp -d)"
mkdir -p "$staging/home"
if cmake --install build --prefix "$staging/prefix" >/dev/null; then
  installed="$(
    cd "$staging" &&
      env -u ANTIKOLT_HOME -u ANTIKOLT_CORE -u ANTIKOLT_ENGINE \
        HOME="$staging/home" QT_QPA_PLATFORM=offscreen \
        "$staging/prefix/bin/antikolt-shell" --selftest 2>&1
  )" || true
  printf '%s\n' "$installed" | grep -E '^(home|core)=' || true
  if ! printf '%s\n' "$installed" | grep -q '^home=ok ' ||
     ! printf '%s\n' "$installed" | grep -q '^core=ok ' ||
     [[ ! -f "$staging/prefix/share/antikolt/home/index.html" ]] ||
     [[ ! -f "$staging/prefix/share/antikolt/home/app.js" ]] ||
     [[ ! -f "$staging/prefix/share/antikolt/home/app.css" ]] ||
     [[ ! -x "$staging/prefix/libexec/antikolt/antikolt-core-service" ]]; then
    echo "installed_layout=FAILED"
    failures=$((failures + 1))
  else
    echo "installed_layout=ok"
  fi
else
  echo "installed_layout=FAILED (cmake --install)"
  failures=$((failures + 1))
fi
rm -rf "$staging"

echo
if [[ ${failures} -eq 0 ]]; then
  echo "ALL CHECKS PASSED"
  exit 0
else
  echo "${failures} check(s) FAILED"
  exit 1
fi
