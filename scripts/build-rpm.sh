#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
#
# Build the Antikolt RPM (M8) in one command. This is the reliable path: it regenerates the source
# tarball from HEAD first, so a stale tarball can never produce an RPM with yesterday's source.
#
#   ./scripts/build-rpm.sh
#
# The engine host + CEF runtime land in /usr/libexec/antikolt, the shell in /usr/bin. The build runs
# as the current user (no sudo); only the final `dnf install` needs sudo, and that is a few seconds.
set -euo pipefail
cd "$(dirname "$0")/.."

# The CEF binary distribution (gitignored cef/ directory), or CEF_ROOT from the environment.
CEF_ROOT="${CEF_ROOT:-$(ls -d cef/cef_binary_*_linux64* 2>/dev/null | head -1 || true)}"
if [[ -z "${CEF_ROOT}" ]]; then
  echo "error: no CEF linux64 distribution under cef/ — download and extract it first" >&2
  exit 2
fi
# rpmbuild changes into the unpacked source tree, so a relative CEF path (the default pick from cef/)
# would make the configure step find no CEF and silently build a shell-only package (S170).
CEF_ROOT="$(cd "$(dirname "${CEF_ROOT}")" && pwd)/$(basename "${CEF_ROOT}")"

# Rust lives in the workspace on this machine; pass that cargo to rpmbuild when no system cargo is used.
if [[ -d ".cargo/bin" ]]; then
  export RUSTUP_HOME="${RUSTUP_HOME:-$PWD/.rustup}"
  export CARGO_HOME="${CARGO_HOME:-$PWD/.cargo}"
  export PATH="$CARGO_HOME/bin:$PATH"
fi
CARGO_BIN="$(command -v cargo || true)"
if [[ -z "${CARGO_BIN}" ]]; then
  echo "error: cargo is required to build the core service — install rust or provide .cargo/bin" >&2
  exit 2
fi

mkdir -p rpmbuild/{SOURCES,SPECS,BUILD,BUILDROOT,RPMS,SRPMS,tmp}

# The RPM builds from a tarball (Source0), so refresh it from HEAD every time.
git archive --format=tar.gz --prefix="antikolt-0.9.0/" -o rpmbuild/SOURCES/antikolt-0.9.0.tar.gz HEAD

# rpmbuild resolves %_topdir from $HOME and %_tmppath from /var/tmp; both must point into the
# workspace (the harness /home and /var/tmp are read-only).
HOME="$PWD" TMPDIR="$PWD/rpmbuild/tmp" rpmbuild -bb \
  --define "_tmppath $PWD/rpmbuild/tmp" \
  --define "cef_root ${CEF_ROOT}" \
  --define "antikolt_cargo ${CARGO_BIN}" \
  --define "antikolt_cargo_supplied 1" \
  packaging/linux/antikolt.spec

RPM="$PWD/rpmbuild/RPMS/x86_64/antikolt-0.9.0-1.fc44.x86_64.rpm"
echo
echo "RPM ready: ${RPM}"
echo "Install:   sudo dnf reinstall '${RPM}'"
