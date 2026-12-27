## Building from Source

OneForAllLauncher is a Rust workspace using Freya/Skia. Install **Rust 1.97 or newer** with [rustup](https://rustup.rs/), plus Git, **Python 3 and a JDK 17+ with `javac`**, and the native build dependencies for your platform. Cargo compiles both Java agents from source automatically; a Java runtime alone is not sufficient for building the launcher.

### Prerequisites

- **Windows:** use the MSVC Rust toolchain and install Visual Studio Build Tools with **Desktop development with C++** and a Windows SDK, plus CMake, Python 3 and a JDK 17+ (set `JAVA_HOME` or put `javac` on PATH).
- **macOS:** install Xcode command-line tools with `xcode-select --install`. Install CMake, pkg-config, Python 3 and a JDK 17+; with Homebrew, use `brew install cmake pkg-config python openjdk@17` and set `JAVA_HOME` to the installed JDK.
- **Linux:** install a C/C++ toolchain, CMake, Clang, pkg-config, Python 3, and the font, windowing, graphics, GTK and D-Bus development libraries below.

On **Ubuntu 22.04**, these match the release workflow's build dependencies:

```sh
sudo apt-get update
sudo apt-get install -y --no-install-recommends \
  build-essential cmake pkg-config clang python3 openjdk-17-jdk \
  libfontconfig-dev libfreetype-dev \
  libgl1-mesa-dev libx11-dev libxcursor-dev libxi-dev libxrandr-dev \
  libxkbcommon-dev libxkbcommon-x11-dev libwayland-dev libdbus-1-dev \
  libgtk-3-dev libayatana-appindicator3-dev
```

Other Linux distributions use different package names. AppImage packaging/running may also need FUSE support; the Ubuntu 22.04 release runner installs `libfuse2`.

### Build and run

Install the GitHub CLI and Minisign alongside the usual build tools. Run these
commands in a Bash-compatible shell, such as Git Bash on Windows. The preparation
script fetches the pinned EOS agent, verifies its signed manifest and GitHub
Actions attestation, and reuses a verified local cache when available.

```sh
git clone https://github.com/OneForAllLauncher/OneForAllLauncher.git
cd OneForAllLauncher
rustup toolchain install stable --profile minimal
rustc +stable --version

agent=$(bash .github/scripts/prepare-eos-agent.sh) &&
    export ONEFORALL_BUNDLED_EOS_JAR="$agent"

cargo +stable build --locked -p oneclient_app --bin oneforall_app -j 2
cargo +stable run --locked -p oneclient_app --bin oneforall_app
```

In fish, use `set -gx ONEFORALL_BUNDLED_EOS_JAR (bash .github/scripts/prepare-eos-agent.sh)`
in place of the assignment and export above. Keep that variable set for builds
and tests in this terminal.

Check that the Rust version is at least 1.97. Run Cargo commands from the repository root. The executable is `target/debug/oneforall_app` on Linux/macOS, or `target/debug/oneforall_app.exe` on Windows. Internal workspace package names still use the `oneclient_` prefix.

Debug builds use the separate **OneForAllLauncher-dev** configuration directory. Release builds use **OneForAllLauncher**, so their accounts and settings are separate. The game library can be shared with upstream OneClient.

For an optimized executable:

```sh
cargo +stable build --locked --release -p oneclient_app --bin oneforall_app -j 2
```

The executable is placed under `target/release/`. Builds can take several minutes and substantial RAM/disk space; use `-j 1` for fewer concurrent compiler jobs. The default release profile uses fat LTO; CI uses thin LTO and 16 codegen units to reduce memory use.

### Checks

```sh
cargo +stable test --locked -p oneclient_auth -j 2
cargo +stable test --locked -p oneclient_core -p oneclient_events -p oneclient_app --lib -j 2 -- --skip components::markdown::image::tests --skip components::lobby::panel::tests
```

Rendering tests are excluded above because the owner tests the UI manually. See [current validation and remaining release checks](validation.md).

### Optional packaging

After building the release executable, Linux users can create DEB and AppImage packages:

```sh
cargo +stable install cargo-packager --version 0.11.8 --locked
NO_STRIP=1 cargo +stable packager --release --packages oneclient_app --formats deb,appimage
```

Output is under `target/release/`. `NO_STRIP=1` avoids linuxdeploy's older strip tool failing on modern system libraries; Cargo already strips the release executable.

See [the release workflow](../.github/workflows/oneclient_release.yml) for Windows NSIS runtime bundling, macOS app/DMG packages, and Linux RPM packaging. Both local Cargo builds and release/nightly CI compile the [offline skin and cape hook](../distribution/offline-skin/README.md) from source.

Publishing updater-enabled releases requires the repository secrets `CARGO_PACKAGER_SIGN_PRIVATE_KEY` and `CARGO_PACKAGER_SIGN_PRIVATE_KEY_PASSWORD`. The workflow signs final update packages and attaches their `.sig` files plus `latest.json` to the release. Only the public verification key at `packages/oneclient_app/assets/updater.pub` belongs in Git; keep an encrypted backup of the private signing key and its password, and preserve this signing identity so installed launchers can verify future releases. These secrets are not needed for building the launcher locally.

