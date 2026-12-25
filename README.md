<p align="center">
  <img src="live_reload/icon.png" alt="Live Project Reloader icon" width="72" height="72" />
</p>

<h1 align="center">Live Project Reloader</h1>

<p align="center">
  A lightweight QGIS 3 plugin for one-click force reloading of the active project file from disk without save prompts.
</p>

---

## Why This Exists

When external scripts, notebooks, or automated GIS workflows modify a `.qgs` / `.qgz` project file on disk, reopening it manually in QGIS usually triggers a save confirmation dialog. **Live Project Reloader** adds a single toolbar button (and menu action) that clears the unsaved flag and immediately reloads the active project from disk.

## Features

- **One-click reload** from the QGIS toolbar or **Plugins → Project Reloader**.
- **No save prompt** — clears the dirty flag before reloading.
- **Clear status feedback** via the QGIS message bar (warning if no saved file exists, success on reload, critical alert if reloading fails).
- **Minimal and dependency-free** — uses only built-in PyQGIS and Qt APIs.

> **Warning:** Clicking the reload button **discards any unsaved changes** in the currently open project immediately without confirmation.

## Requirements

- QGIS `3.0` or newer

## Installation

### Option 1: Install from ZIP (Recommended)

1. Download or create a `.zip` archive containing the `live_reload/` folder (see [Packaging](#packaging)).
2. Open QGIS and go to **Plugins → Manage and Install Plugins… → Install from ZIP**.
3. Select the zip file and click **Install Plugin**.
4. Enable **Live Project Reloader** under the **Installed** tab if it is not enabled automatically.

### Option 2: Manual Copy

Copy the `live_reload/` folder into your active QGIS user profile's plugins directory:

- **Windows:** `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\`
- **macOS:** `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/`
- **Linux:** `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/`

Restart QGIS and enable **Live Project Reloader** in **Plugins → Manage and Install Plugins… → Installed**.

## Usage

1. Open a saved `.qgs` or `.qgz` project in QGIS.
2. When the project file is updated externally on disk, click the blue reload icon in the toolbar or select **Plugins → Project Reloader → Reload Project from Disk (Discard Unsaved)**.
3. QGIS immediately reloads the file from disk and shows a confirmation message in the message bar.

## Repository Structure

```text
qgis-live-reload/
├── live_reload/
│   ├── __init__.py      # QGIS classFactory entry point
│   ├── plugin.py        # Toolbar/menu registration and reload logic
│   ├── metadata.txt     # QGIS plugin metadata
│   └── icon.png         # Toolbar icon (128x128 RGBA)
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Packaging

To build an installable ZIP file from the repository root:

**PowerShell (Windows):**
```powershell
Compress-Archive -Path live_reload -DestinationPath live_reload.zip -Force
```

**macOS / Linux:**
```bash
zip -r live_reload.zip live_reload -x "**/__pycache__/*"
```

## License

This project is licensed under the [MIT License](LICENSE).
