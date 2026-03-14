# Git Commit Summaries — Item Tracker v1.0.0

Recommended commit sequence for publishing to GitHub.
Each commit is atomic and follows the Conventional Commits specification.

---

### Commit 1
```
chore: initial repository scaffold

Set up directory structure for Item Tracker custom HA integration.
Created custom_components/item_tracker/ with placeholder files and
translations/ subdirectory. Added .gitignore to exclude __pycache__,
*.pyc, and .storage files.
```

---

### Commit 2
```
feat(core): add manifest, constants, and persistent storage layer

- manifest.json: HA integration metadata including domain, version,
  config_flow flag, and iot_class
- const.py: domain constant, storage key/version, and attribute keys
  for id, name, and image
- store.py: ItemStore class wrapping HA's Store helper with full async
  CRUD — add, update, delete; UUID generation and date_added timestamp
```

---

### Commit 3
```
feat(config_flow): add multi-instance setup and options flow

config_flow.py implements:
- ItemTrackerConfigFlow: named instance setup with unique_id based on
  title, allowing multiple independent tracker instances
- ItemTrackerOptionsFlow: menu-driven options UI with three steps —
  add_item, edit_item (two-step: select then edit), delete_item with
  confirmation checkbox
- All forms use HA selector components for text, number, and boolean
- strings.json and translations/en.json with full UI copy for all
  steps, errors, and abort reasons
```

---

### Commit 4
```
feat(sensor): add per-item sensor entities with photo thumbnail

sensor.py:
- ItemSensor: one sensor entity per tracked item
- native_value returns quantity (with unit) when set, falls back to
  item name
- entity_picture property returns photo path, displayed as entity
  thumbnail throughout HA UI
- extra_state_attributes exposes item_id, name, quantity, unit,
  photo_path, date_added
- All sensors grouped under a single DeviceInfo per tracker instance
  named after the tracker title
- Default icon: mdi:package-variant
```

---

### Commit 5
```
feat(fields): add quantity and unit fields to items

Extended item data model to include quantity (float) and unit (string).
Updated:
- store.py: async_add_item and async_update_item accept quantity and unit
- config_flow.py: _item_schema() helper centralises add/edit form schema
  with number selector for quantity and text selector for unit
- sensor.py: native_unit_of_measurement set from item unit field
- strings.json / translations/en.json: labels for quantity and unit
  fields added to add_item and edit_item_details steps
```

---

### Commit 6
```
feat(multi-instance): allow multiple named tracker instances

Removed single-instance restriction. Config flow now prompts for a
Tracker Name on setup and uses the lowercased title as the unique_id.
Attempting to create two instances with the same name shows an
already_configured abort. Each instance has its own independent
storage key and set of sensor entities.
```

---

### Commit 7
```
docs: add README, CONTRIBUTING, CHANGELOG, LICENSE, and commit summaries

README.md:
- Manual installation instructions with file structure diagram
- Setup walkthrough for adding tracker instances
- Full item management guide (add, edit, delete)
- Photo upload and path instructions
- Sensor entity reference with attribute table and example state
- Two automation examples (low stock alert, daily reminder)
- Data storage location and notes
- Update instructions
- Troubleshooting section covering common issues

CONTRIBUTING.md:
- Dev environment setup (Python venv, Samba, SSH)
- Code style guidelines (black, isort, type hints)
- Conventional Commits reference with examples
- PR process checklist
- Project structure reference

CHANGELOG.md: v1.0.0 release notes in Keep a Changelog format

LICENSE: MIT license

COMMIT_SUMMARIES.md: this file
```

---

### Commit 8 (Tag: v1.0.0)
```
chore(release): tag v1.0.0

- manifest.json version confirmed at 1.0.0
- CHANGELOG.md release date set to 2026-03-13
```
