<div align="center">
  <a href="https://oneforalllauncher.github.io/">
    <img src="docs/fork-icon/oneforall-icon.svg" alt="OneForAll Launcher icon" width="128">
  </a>
  <h1>
    <a href="https://oneforalllauncher.github.io/">OneForAll Launcher</a>
  </h1>
</div>

A fork of OneClient that adds standalone offline accounts without requiring Microsoft sign-in, plus support for OneForAll, Ely.by, and custom authentication servers.

<div>

[![Latest GitHub release](https://img.shields.io/github/v/release/OneForAllLauncher/OneForAllLauncher?label=Release&style=for-the-badge&color=b18cff&logo=github&logoColor=b18cff)](https://github.com/OneForAllLauncher/OneForAllLauncher/releases/latest)
[![Stable upstream sync](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FOneForAllLauncher%2FOneForAllLauncher%2Fbadges%2Fupstream-sync.json&style=for-the-badge&color=b18cff&logo=github&logoColor=b18cff)](https://github.com/OneForAllLauncher/OneForAllLauncher/actions/workflows/upstream_sync.yml)
![Supported platforms](https://img.shields.io/badge/Platform-macOS%20%7C%20Windows%20%7C%20Linux-b18cff?style=for-the-badge)
[![GitHub stars](https://img.shields.io/github/stars/OneForAllLauncher/OneForAllLauncher?label=Stars&style=for-the-badge&color=b18cff&logo=github&logoColor=b18cff)](https://github.com/OneForAllLauncher/OneForAllLauncher/stargazers)
[![GitHub downloads](https://img.shields.io/github/downloads/OneForAllLauncher/OneForAllLauncher/total?label=Downloads&style=for-the-badge&color=b18cff&logo=github&logoColor=b18cff)](https://github.com/OneForAllLauncher/OneForAllLauncher/releases)
[![Discord](https://img.shields.io/discord/1577483281627087009?label=Discord&style=for-the-badge&color=b18cff&logo=discord&logoColor=b18cff)](https://discord.gg/xByhcV7RwR)

</div>

</div>

**[Download OneForAllLauncher](https://oneforalllauncher.github.io/downloads/)** · [Releases](https://github.com/OneForAllLauncher/OneForAllLauncher/releases) · [Changelog](https://github.com/OneForAllLauncher/OneForAllLauncher/blob/main/FORK_CHANGELOG.md) · [Discord](https://discord.gg/xByhcV7RwR) · [Issues](https://github.com/OneForAllLauncher/OneForAllLauncher/issues)
## Installation

You can install the latest version of **OneForAll Launcher** from our [official website](https://oneforalllauncher.github.io) or download it directly from [GitHub Releases](https://github.com/OneForAllLauncher/OneForAllLauncher/releases/latest).

| Windows (x86_64 & ARM64) | macOS (Intel & Apple Silicon) | Linux (x86_64) |
| ------------------------ | ----------------------------- | -------------- |
| Installer 🔄             | DMG 🔄                        | AppImage 🔄    |
|                          | App Bundle 🔄                 | DEB            |
|                          |                               | RPM            |
|                          |                               | Flatpak        |

> 🔄 = Supports built-in automatic updates when enabled.

### Installation Troubleshooting

Windows SmartScreen or macOS Gatekeeper may display security warnings when installing or launching OneForAll Launcher. This is expected for applications distributed outside their respective app stores.

See [installation troubleshooting](docs/installation-troubleshooting.md) for download verification, installation guidance, game library settings and updates.
## Screenshots

<details>
  <summary>Browse the screenshot gallery</summary>

  <table>
    <tr>
      <td align="center">
        <a href="docs/screenshots/onboarding-account-page.png"><img src="docs/screenshots/onboarding-account-page.png" alt="Onboarding account page" width="420" /></a><br />
        <sub>Account setup</sub>
      </td>
      <td align="center">
        <a href="docs/screenshots/account-manager.png"><img src="docs/screenshots/account-manager.png" alt="Account manager" width="420" /></a><br />
        <sub>Account manager</sub>
      </td>
    </tr>
    <tr>
      <td align="center">
        <a href="docs/screenshots/offline-account-add-popup.png"><img src="docs/screenshots/offline-account-add-popup.png" alt="Offline account add popup" width="420" /></a><br />
        <sub>Offline accounts</sub>
      </td>
      <td align="center">
        <a href="docs/screenshots/ely-by-account-add-popup.png"><img src="docs/screenshots/ely-by-account-add-popup.png" alt="Ely.by account add popup" width="420" /></a><br />
        <sub>Ely.by sign-in</sub>
      </td>
    </tr>
    <tr>
      <td align="center">
        <a href="docs/screenshots/oneforall-account-add-popup.png"><img src="docs/screenshots/oneforall-account-add-popup.png" alt="OneForAll account sign-in" width="420" /></a><br />
        <sub>OneForAll sign-in</sub>
      </td>
      <td align="center">
        <a href="docs/screenshots/offline-local-skin-picker.png"><img src="docs/screenshots/offline-local-skin-picker.png" alt="Local skin picker for offline accounts" width="420" /></a><br />
        <sub>Offline account local skin picker</sub>
      </td>
    </tr>
    <tr>
      <td align="center">
        <a href="docs/screenshots/offline-local-cape-picker.png"><img src="docs/screenshots/offline-local-cape-picker.png" alt="Local cape picker for offline accounts" width="420" /></a><br />
        <sub>Offline account local cape picker</sub>
      </td>
      <td align="center">
        <a href="docs/screenshots/elyby-skin-ingame.png"><img src="docs/screenshots/elyby-skin-ingame.png" alt="Ely.by skin in game" width="420" /></a><br />
        <sub>Ely.by skin in game</sub>
      </td>
    </tr>
  </table>

</details>

## AI Usage disclosure

> [!WARNING]
> This is a fork built and maintained with **AI**.

## Features

- Create offline accounts without signing in to Microsoft, with username validation, random-name generators, an invalid-name override and optional online-name checks.
- Sign in with Microsoft, OneForAll, [Ely.by](https://ely.by/) or a custom Yggdrasil authentication server.
- Sign in with a Minecraft Token, including a token file. Preview the account and choose whether to save its credentials.
- Use the same username across different account types and pick the last account used for an instance.
- Continue local play with the saved profile during a temporary OneForAll, Ely.by or custom authentication service outage.
- Customize offline skins, capes and outfits in the Wardrobe. Import skins and capes from files or URLs, import skins by username, and choose from Minecraft capes. These appearances are visible only on your client.
- Manage your OneForAll skin, capes and outfits in the Wardrobe.
- View Ely.by skins in game and manage them through the Wardrobe link.
- Use Force skin to prefer your own offline, Ely.by or custom-account skin on your client which overrides server provided skins.
- Use OneForAll Plus for friends, chat, parties, world hosting and voice.
- Launch OneForAll Plus with the included Helper agent and configured service connection, with agent update checks and settings.
- Share a game library with OneClient or keep separate libraries. Accounts and settings remain separate.
- Get launcher updates on supported installations, or check manually.
- Free and open-source under GPL-3.0-only.
- ...all the OneLauncher/OneClient's features
## Fork Sync Notice

This fork typically syncs with stable upstream OneLauncher release commits within a week.

For delays or issues, contact me on [Discord](https://discord.com/users/1476376719668674620) or open a [GitHub Issue](https://github.com/OneForAllLauncher/OneForAllLauncher/issues).
### Known limitations

See [known limitations](docs/known-limitations.md) for account, PolyPlus and platform signing details.

## Building from Source

See the [build guide](docs/building-from-source.md) for prerequisites, build commands, tests and packaging.

## Privacy & Network Requests

The launcher stores accounts, settings and logs locally. It contacts your account provider, game and content providers, and GitHub as needed for sign-in, downloads and updates.

OneForAll account and Plus services process profile, social and multiplayer data. Epic Online Services supports multiplayer connectivity and voice. See the [OneForAll Privacy Policy](docs/legal/privacy-v1.md) for details.

## About this fork

OneForAll Launcher is independently maintained and is **not endorsed by Polyfrost**. Fork specific Contributions and bug reports are welcome through this repository's issues and pull requests.

## License

**OneForAllLauncher, a fork of OneClient by Polyfrost.** This project is licensed under the **GNU General Public License, version 3 only (GPL-3.0-only)**. See [LICENSE](LICENSE) for the license terms and [ATTRIBUTION.md](ATTRIBUTION.md) for original credits and third-party notices.

[![License](https://img.shields.io/github/license/OneForAllLauncher/OneForAllLauncher?style=for-the-badge)](https://github.com/OneForAllLauncher/OneForAllLauncher/blob/main/LICENSE)
