# 📦 Item Tracker for Home Assistant

[![HA Version](https://img.shields.io/badge/Home%20Assistant-2024.1%2B-blue.svg)](https://www.home-assistant.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Release](https://img.shields.io/github/v/release/RichardA1/item-tracker)](https://github.com/RichardA1/item-tracker/releases)

A flexible, user-friendly Home Assistant custom integration for tracking any collection of items — medications, tools, supplies, books, or anything else. Each tracker instance is independently named and managed, and each item gets its own HA sensor entity complete with photo thumbnail, quantity, and unit of measurement.

---

## ✨ Features

- **Multiple named tracker instances** — create separate trackers for Medications, Tools, Pantry items, etc.
- **Per-item sensor entities** — each item becomes a sensor in HA with quantity and unit
- **Photo support** — attach a photo to each item; displayed as the entity thumbnail throughout HA
- **Quantity + unit tracking** — track how many you have and in what unit (pills, ml, kg, etc.)
- **Full CRUD via HA UI** — add, edit, and delete items through Settings → Integrations
- **Persistent storage** — all data survives HA restarts
- **Automation ready** — use item sensors in dashboards, automations, and scripts

---

## 📋 Requirements

- Home Assistant **2024.1.0** or newer
- Access to your HA `config` directory (via Samba share, SSH, or File Editor add-on)

---

## 🚀 Installation

Item Tracker is installed manually by copying the integration files directly into your Home Assistant configuration directory.

### Step 1 — Download the integration

Download the [latest release](https://github.com/RichardA1/item-tracker/releases) from GitHub, or clone the repository:

```bash
git clone https://github.com/RichardA1/item-tracker.git
```

### Step 2 — Copy files to Home Assistant

Copy the `custom_components/item_tracker/` folder into your HA config directory:

**Via Samba share (Windows):**
1. Open `\\homeassistant\config` in Windows Explorer
2. Navigate into `custom_components\` (create it if it doesn't exist)
3. Copy the `item_tracker\` folder inside

**Via SSH:**
```bash
scp -r custom_components/item_tracker/ homeassistant@your-ha-ip:/config/custom_components/
```

**Via File Editor add-on:**
Upload the files one by one through the HA File Editor add-on.

### Step 3 — Verify the file structure

After copying, your HA config directory should contain:

```
config/
└── custom_components/
    └── item_tracker/
        ├── __init__.py
        ├── config_flow.py
        ├── const.py
        ├── manifest.json
        ├── sensor.py
        ├── store.py
        ├── strings.json
        └── translations/
            └── en.json
```

> ⚠️ The `item_tracker` folder must sit **directly** inside `custom_components/` — not nested inside another folder.

### Step 4 — Restart Home Assistant

Go to **Settings → System → Restart** and wait for HA to come back up.

---

## ⚙️ Setup

### Adding a Tracker Instance

1. Go to **Settings → Integrations**
2. Click **+ Add Integration**
3. Search for **Item Tracker**
4. Enter a **Tracker Name** (e.g. `Medications`, `Tools`, `Pantry`)
5. Click **Submit**

You can repeat this process to create as many separate tracker instances as you need. Each instance is completely independent with its own items and sensors. Two instances cannot share the same name.

---

## 💊 Managing Items

### Adding an Item

1. Go to **Settings → Integrations**
2. Find your tracker instance and click **Configure** (the ⚙️ gear icon)
3. Choose **Add a new item**
4. Fill in the form:
   - **Name** *(required)* — the item name, e.g. `Metformin`
   - **Quantity** — how many you currently have, e.g. `120`
   - **Unit** — the unit of measurement, e.g. `pills`, `ml`, `tablets`
   - **Photo path** — path to a photo (see [Adding Photos](#-adding-photos) below)
5. Click **Submit**

### Editing an Item

1. Go to **Settings → Integrations → [Your Tracker] → Configure**
2. Choose **Edit an existing item**
3. Select the item from the dropdown
4. Update any fields and click **Submit**

### Deleting an Item

1. Go to **Settings → Integrations → [Your Tracker] → Configure**
2. Choose **Delete an item**
3. Select the item from the dropdown
4. Check the confirmation box
5. Click **Submit**

---

## 📸 Adding Photos

Photos are referenced by their path within Home Assistant's file system.

### Step 1 — Upload your photo to HA

1. Go to **Settings → Media**
2. Click **My media** in the left sidebar
3. Click **⋮ menu → Upload media**
4. Select your photo from your computer
5. HA saves it at `/media/local/yourfilename.jpg`

### Step 2 — Enter the path when adding or editing an item

In the **Photo path** field, enter the path to your uploaded file:

```
/media/local/metformin.jpg
```

**Tips:**
- Supported formats: JPG, PNG, WebP
- Keep filenames simple — no spaces, use hyphens (e.g. `blood-pressure-med.jpg`)
- The photo will appear as the entity thumbnail throughout HA — in dashboards, the entity list, and automations

---

## 📊 Sensor Entities

Each item you add creates a sensor entity in Home Assistant.

### Entity ID format

```
sensor.<item_name>
```

For example, an item named `Metformin` creates `sensor.metformin`.

### Sensor state

The sensor state shows the item's **quantity**. If quantity is 0 or not set, it shows the item name.

### Sensor attributes

| Attribute | Description |
|-----------|-------------|
| `name` | The item name |
| `quantity` | Current quantity on hand |
| `unit` | Unit of measurement |
| `photo_path` | Path to the item photo |
| `item_id` | Unique UUID for the item |
| `date_added` | ISO timestamp when the item was added |

### Example state

```yaml
entity_id: sensor.metformin
state: 120
unit_of_measurement: pills
attributes:
  name: Metformin
  quantity: 120
  unit: pills
  photo_path: /media/local/metformin.jpg
  item_id: 5df161e5-2c52-4da4-ad0e-4a659498ca5a
  date_added: "2026-03-13T14:22:00.123456"
```

---

## 🔔 Automation Examples

### Alert when quantity is low

```yaml
automation:
  - alias: "Low stock alert"
    trigger:
      - platform: numeric_state
        entity_id: sensor.metformin
        below: 10
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "⚠️ Low Stock"
          message: >
            {{ state_attr('sensor.metformin', 'name') }} is running low —
            only {{ states('sensor.metformin') }}
            {{ state_attr('sensor.metformin', 'unit') }} remaining.
```

### Daily reminder with current stock level

```yaml
automation:
  - alias: "Morning medication reminder"
    trigger:
      - platform: time
        at: "08:00:00"
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "💊 Morning Reminder"
          message: >
            Time to take your medications!
            Metformin: {{ states('sensor.metformin') }} pills remaining.
```

---

## 🗂️ Data Storage

Item data is stored in HA's `.storage` directory and persists across restarts:

```
config/.storage/item_tracker.items
```

This is a plain JSON file. You can inspect it at any time via your Samba share or SSH.

> ⚠️ Do not manually edit this file while HA is running.

---

## 🔄 Updating the Integration

To update to a newer version:

1. Download the latest release from [GitHub Releases](https://github.com/RichardA1/item-tracker/releases)
2. Delete the existing `custom_components/item_tracker/` folder from your HA config
3. Copy the new `item_tracker/` folder in its place
4. Restart Home Assistant via **Settings → System → Restart**

Your data is stored separately in `.storage/` and is never affected by updates.

---

## 🔧 Troubleshooting

### Integration not appearing in search
- Confirm the `item_tracker` folder is directly inside `custom_components/` with no extra nesting
- Confirm `__init__.py` is present inside the folder
- Restart HA and try again
- Check **Settings → System → Logs** for any Python errors mentioning `item_tracker`

### "Error" screen when opening Configure
- Check **Settings → System → Logs** and filter for `item_tracker`
- The most common fix is to delete the integration, restart HA, and re-add it

### Sensors not appearing after adding items
- Sensors are created at startup — after adding your first item, restart HA
- Check **Developer Tools → States** and search for the item name

### Photo not showing as entity thumbnail
- Verify the path starts with `/media/local/` and the filename matches exactly (case-sensitive on Linux)
- Confirm the file was uploaded via **Settings → Media → My media**
- Hard refresh your browser with `Ctrl + Shift + R`

### Changes not taking effect
- After copying updated files via Samba, always restart HA
- If the UI still looks wrong after restart, hard refresh your browser (`Ctrl + Shift + R`)

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, coding standards, and pull request guidelines.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

Built with ❤️ for the Home Assistant community. Designed to be simple, stable, and extensible.
