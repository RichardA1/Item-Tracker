# Contributing to Item Tracker

Thank you for your interest in contributing! This document covers everything you need to get set up and submit changes.

---

## Development Setup

### Prerequisites

- Python 3.11 or newer
- A Home Assistant instance for testing (HAOS, Docker, or devcontainer)
- Git

### 1. Fork and clone

```bash
git clone https://github.com/YOUR_USERNAME/item-tracker.git
cd item-tracker
```

### 2. Set up a Python environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install homeassistant
```

### 3. Install into your test HA instance

Copy the integration folder into your HA config:

**Via Samba (Windows):**
Copy `custom_components/item_tracker/` to `\\homeassistant\config\custom_components\`

**Via SSH:**
```bash
scp -r custom_components/item_tracker/ homeassistant@your-ha-ip:/config/custom_components/
```

Then restart HA via **Settings → System → Restart**.

---

## Making Changes

When editing integration files, the general workflow is:

1. Edit the file on your development machine
2. Copy the updated file to your HA `custom_components/item_tracker/` folder
3. Restart HA
4. Test the change

For changes to `strings.json` or `translations/en.json`, a browser hard refresh (`Ctrl + Shift + R`) may be enough without a full HA restart.

---

## Code Style

- Follow [PEP 8](https://pep8.org/) and the [HA development guidelines](https://developers.home-assistant.io/docs/development_guidelines)
- Use `black` for formatting: `black custom_components/`
- Use `isort` for import ordering: `isort custom_components/`
- All public functions must have type hints
- All new features should include a note in `CHANGELOG.md`

---

## Commit Message Convention

This project uses [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short description>
```

**Types:**

| Type | When to use |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `refactor` | Code change with no feature or fix |
| `test` | Adding or updating tests |
| `chore` | Maintenance, dependencies, CI |

**Examples:**

```
feat(sensor): add entity_picture support for item thumbnails
fix(store): prevent KeyError when storage file is missing
docs(readme): add troubleshooting section for photo paths
chore(manifest): bump version to 1.1.0
```

---

## Pull Request Process

1. Create a branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```

2. Make your changes and test them in a real HA instance

3. Ensure your code is formatted:
   ```bash
   black custom_components/
   isort custom_components/
   ```

4. Update `CHANGELOG.md` with a summary of your changes under `[Unreleased]`

5. Submit a pull request with:
   - A clear title following the commit convention
   - A description of what changed and why
   - Screenshots for any UI changes
   - Reference to any related issues (e.g. `Closes #12`)

---

## Project Structure

```
item-tracker/
├── custom_components/item_tracker/
│   ├── __init__.py       # Integration setup, platform registration
│   ├── config_flow.py    # UI config and options flows (add/edit/delete)
│   ├── const.py          # Constants and attribute keys
│   ├── manifest.json     # HA integration metadata
│   ├── sensor.py         # Sensor entity per item
│   ├── store.py          # Persistent storage abstraction
│   ├── strings.json      # UI text (source of truth)
│   └── translations/
│       └── en.json       # English translations (copy of strings.json)
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

---

## Reporting Issues

Use [GitHub Issues](https://github.com/RichardA1/item-tracker/issues) and include:

- Home Assistant version (Settings → System → About)
- Integration version (found in `manifest.json`)
- Steps to reproduce
- Expected vs actual behaviour
- Relevant log output (Settings → System → Logs, filter by `item_tracker`)
