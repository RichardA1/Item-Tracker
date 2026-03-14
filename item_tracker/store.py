"""Storage handler for Item Tracker."""
from __future__ import annotations

import logging
import uuid
from datetime import datetime
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store

from .const import ATTR_ID, ATTR_IMAGE, ATTR_NAME, STORAGE_KEY, STORAGE_VERSION

_LOGGER = logging.getLogger(__name__)


class ItemStore:
    def __init__(self, hass: HomeAssistant) -> None:
        self._store = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self._data: dict[str, Any] = {"items": {}}

    async def async_load(self) -> None:
        stored = await self._store.async_load()
        if stored:
            self._data = stored

    async def async_save(self) -> None:
        await self._store.async_save(self._data)

    def get_items(self) -> dict[str, Any]:
        return self._data.get("items", {})

    def get_item(self, item_id: str) -> dict[str, Any] | None:
        return self._data.get("items", {}).get(item_id)

    async def async_add_item(
        self, name: str, image: str, quantity: float, unit: str
    ) -> dict[str, Any]:
        item_id = str(uuid.uuid4())
        item = {
            ATTR_ID: item_id,
            ATTR_NAME: name,
            ATTR_IMAGE: image,
            "quantity": quantity,
            "unit": unit,
            "date_added": datetime.now().isoformat(),
        }
        self._data.setdefault("items", {})[item_id] = item
        await self.async_save()
        return item

    async def async_update_item(
        self, item_id: str, name: str, image: str, quantity: float, unit: str
    ) -> dict[str, Any] | None:
        items = self._data.get("items", {})
        if item_id not in items:
            return None
        items[item_id][ATTR_NAME] = name
        items[item_id][ATTR_IMAGE] = image
        items[item_id]["quantity"] = quantity
        items[item_id]["unit"] = unit
        await self.async_save()
        return items[item_id]

    async def async_delete_item(self, item_id: str) -> bool:
        items = self._data.get("items", {})
        if item_id not in items:
            return False
        del items[item_id]
        await self.async_save()
        return True
