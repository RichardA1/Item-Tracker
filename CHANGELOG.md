# Changelog

All notable changes to Item Tracker will be documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.0.0] — 2026-03-13

### Added

- Initial release of Item Tracker for Home Assistant
- Multiple named tracker instances — create separate trackers (e.g. Medications, Tools, Pantry)
- Full CRUD via HA options flow UI — add, edit, and delete items through Settings → Integrations → Configure
- Per-item sensor entities with quantity as state and unit of measurement
- `entity_picture` support — item photos display as entity thumbnails throughout HA
- Persistent storage via HA's `Store` helper — survives restarts
- Fields per item: name, quantity, unit, photo path, date added
- `strings.json` and `translations/en.json` for full HA UI translation support

---

## [Unreleased]

### Planned
- Lovelace custom card for rich dashboard display
- Service calls for updating quantity from automations
- Low-stock binary sensor per item
- Additional language translations
