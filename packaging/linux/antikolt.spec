# SPDX-License-Identifier: MPL-2.0
#
# Antikolt RPM package (Fedora / Nobara). S169, first draft.
#
# The engine host links Chromium Embedded Framework, which is NOT packaged by Fedora. The CEF binary
# distribution (158.0.3 linux64, ~1.4 GB libcef.so) must be present at build time. Two supported ways:
#
#   1. Bundled: extract the CEF archive into the repo's `cef/` directory (gitignored) and run
#      `rpmbuild` from the repo root — the build step picks it up automatically.
#   2. External: `rpmbuild --define "cef_root /path/to/cef_binary_..."`.
#
# The GPG-signed repo metadata (docs/HU/14-KODALAS.md §4) is generated separately, not by this spec.

%global cef_root %{?cef_root}%{!?cef_root:%{_topdir}/BUILD/cef}

# CEF's prebuilt libcef.so (and its dll wrapper) are not LTO-compatible: linking them with Fedora's
# -flto=auto leaves every CEF symbol undefined. Build this package without LTO (S169).
%global _lto_cflags %{nil}

# The package is dominated by CEF's 1.49 GB unstripped libcef.so. Level-19 zstd (Fedora's default) and
# the debuginfo pass make the build crawl for no user-visible gain here, so use a fast zstd level and
# skip the debug sub-packages (re-enable for a release build).
%global _binary_payload w3.zstdio
%global debug_package %{nil}

# The core service is Rust (S170). A system cargo/rust is the default; build-rpm.sh can pass the
# workspace's rustup toolchain instead, in which case the two BuildRequires are not needed.
%{!?antikolt_cargo:%global antikolt_cargo cargo}
%if 0%{?antikolt_cargo_supplied} == 0
BuildRequires:  cargo
BuildRequires:  rust
%endif

Name:           antikolt
Version:        0.9.0
Release:        1%{?dist}
Summary:        Low-memory, card-based browser
License:        MPL-2.0
URL:            https://github.com/svandor/Antikolt
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  glib2-devel
BuildRequires:  gtk3-devel
BuildRequires:  nss-devel
BuildRequires:  alsa-lib-devel
BuildRequires:  libX11-devel
BuildRequires:  libXcomposite-devel
BuildRequires:  libXdamage-devel
BuildRequires:  libXext-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXScrnSaver-devel
BuildRequires:  mesa-libEGL-devel
BuildRequires:  mesa-libGLES-devel
BuildRequires:  libdrm-devel

Requires:       qt6-qtbase
Requires:       qt6-qtdeclarative
Requires:       qt6-qtsvg

%description
Antikolt is a low-memory, card-based web browser. Pages live as cards that can
hibernate; every store is SQLite; the shell is Qt 6 and the engine is Chromium
Embedded Framework, in separate processes.

%prep
%setup -q

%build
%cmake \
  -DBUILD_SHARED_LIBS=OFF \
  -DANTIKOLT_CEF_ROOT="%{cef_root}" \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build
# The Rust core is installed by the CMake install step when target/release/antikolt-core-service exists.
%{antikolt_cargo} build --release --locked -p antikolt-core-service

%install
%cmake_install
install -Dm644 packaging/linux/antikolt.desktop %{buildroot}%{_datadir}/applications/antikolt.desktop
for size in 16 24 32 48 64 128 256 512; do
  install -Dm644 packaging/linux/icons/antikolt-${size}.png \
    %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/antikolt.png
done
install -Dm644 assets/antikolt.svg \
  %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/antikolt.svg
install -Dm644 THIRD-PARTY-NOTICES.txt %{buildroot}%{_licensedir}/antikolt/THIRD-PARTY-NOTICES.txt

%files
%license THIRD-PARTY-NOTICES.txt
%{_bindir}/antikolt-shell
%{_libexecdir}/antikolt/antikolt-engine-host
%{_libexecdir}/antikolt/antikolt-core-service
%{_libexecdir}/antikolt/libcef.so
%{_libexecdir}/antikolt/chrome-sandbox
%{_libexecdir}/antikolt/libvk_swiftshader.so
%{_libexecdir}/antikolt/libvulkan.so.1
%{_libexecdir}/antikolt/icudtl.dat
%{_libexecdir}/antikolt/v8_context_snapshot.bin
%{_libexecdir}/antikolt/vk_swiftshader_icd.json
%{_libexecdir}/antikolt/resources.pak
%{_libexecdir}/antikolt/chrome_100_percent.pak
%{_libexecdir}/antikolt/chrome_200_percent.pak
%{_libexecdir}/antikolt/locales/
%{_datadir}/antikolt/home/
%{_datadir}/applications/antikolt.desktop
%{_datadir}/icons/hicolor/*/apps/antikolt.png
%{_datadir}/icons/hicolor/scalable/apps/antikolt.svg

%post
update-desktop-database -q %{_datadir}/applications 2>/dev/null || :
gtk-update-icon-cache -q %{_datadir}/icons/hicolor 2>/dev/null || :

%postun
update-desktop-database -q %{_datadir}/applications 2>/dev/null || :

%changelog
* Tue Dec 15 2026 Varga Sándor <info@vargasandor.hu> - 0.9.0-1
- First Linux RPM package (M8, slice 169)
