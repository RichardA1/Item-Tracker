"""Sensor platform for Item Tracker."""
from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import ATTR_ID, ATTR_IMAGE, ATTR_NAME, DOMAIN
from .store import ItemStore

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    store: ItemStore = hass.data[DOMAIN][entry.entry_id]
    entities = [ItemSensor(entry, item) for item in store.get_items().values()]
    async_add_entities(entities, update_before_add=True)


class ItemSensor(SensorEntity):
    """A sensor representing a single tracked item."""

    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, entry: ConfigEntry, item: dict[str, Any]) -> None:
        self._entry = entry
        self._item = item
        self._attr_unique_id = f"item_tracker_{item[ATTR_ID]}"
        self._attr_name = item[ATTR_NAME]

        # Use quantity as the unit of measurement if a unit is set
        unit = item.get("unit", "").strip()
        if unit:
            self._attr_native_unit_of_measurement = unit

    @property
    def native_value(self) -> str | float:
        """Return quantity if set, otherwise the item name."""
        qty = self._item.get("quantity")
        if qty is not None and qty != 0:
            return qty
        return self._item[ATTR_NAME]

    @property
    def entity_picture(self) -> str | None:
        """Return the image path — displays as the entity thumbnail."""
        path = self._item.get(ATTR_IMAGE, "")
        return path if path else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        return {
            "item_id": self._item.get(ATTR_ID),
            "name": self._item.get(ATTR_NAME),
            "quantity": self._item.get("quantity", 0),
            "unit": self._item.get("unit", ""),
            "photo_path": self._item.get(ATTR_IMAGE, ""),
            "date_added": self._item.get("date_added"),
        }

    @property
    def device_info(self) -> DeviceInfo:
        return DeviceInfo(
            identifiers={(DOMAIN, self._entry.entry_id)},
            name=self._entry.title,
            manufacturer="Custom Integration",
        )

    @property
    def icon(self) -> str:
        return "mdi:package-variant"
