"""Config flow for Item Tracker."""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import selector

from .const import ATTR_IMAGE, ATTR_NAME, DOMAIN
from .store import ItemStore

_LOGGER = logging.getLogger(__name__)


def _get_store(hass, entry_id) -> ItemStore:
    return hass.data[DOMAIN][entry_id]


def _item_schema(defaults: dict | None = None) -> vol.Schema:
    """Shared schema for add and edit forms."""
    d = defaults or {}
    return vol.Schema({
        vol.Required(ATTR_NAME, default=d.get(ATTR_NAME, "")): selector.selector(
            {"text": {"type": "text"}}
        ),
        vol.Optional("quantity", default=d.get("quantity", 0)): selector.selector(
            {"number": {"min": 0, "max": 99999, "step": 0.5, "mode": "box"}}
        ),
        vol.Optional("unit", default=d.get("unit", "")): selector.selector(
            {"text": {"type": "text"}}
        ),
        vol.Optional(ATTR_IMAGE, default=d.get(ATTR_IMAGE, "")): selector.selector(
            {"text": {"type": "text"}}
        ),
    })


class ItemTrackerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Config flow — allows multiple named instances."""

    VERSION = 1

    async def async_step_user(self, user_input=None) -> FlowResult:
        errors = {}
        if user_input is not None:
            title = user_input["title"].strip()
            if not title:
                errors["title"] = "title_required"
            else:
                await self.async_set_unique_id(title.lower())
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title=title, data={"title": title})

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("title", default=""): selector.selector(
                    {"text": {"type": "text"}}
                ),
            }),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return ItemTrackerOptionsFlow(config_entry)


class ItemTrackerOptionsFlow(config_entries.OptionsFlow):
    """Options flow — add / edit / delete items."""

    def __init__(self, config_entry) -> None:
        self._entry_id = config_entry.entry_id
        self._selected_id = None

    async def async_step_init(self, user_input=None) -> FlowResult:
        return self.async_show_menu(
            step_id="init",
            menu_options=["add_item", "edit_item", "delete_item"],
        )

    # ── Add ───────────────────────────────────────────────────────────────────

    async def async_step_add_item(self, user_input=None) -> FlowResult:
        errors = {}
        if user_input is not None:
            name = user_input.get(ATTR_NAME, "").strip()
            if not name:
                errors[ATTR_NAME] = "name_required"
            else:
                store = _get_store(self.hass, self._entry_id)
                await store.async_add_item(
                    name=name,
                    image=user_input.get(ATTR_IMAGE, "").strip(),
                    quantity=float(user_input.get("quantity", 0)),
                    unit=user_input.get("unit", "").strip(),
                )
                return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="add_item",
            data_schema=_item_schema(),
            errors=errors,
        )

    # ── Edit — Step 1: pick item ──────────────────────────────────────────────

    async def async_step_edit_item(self, user_input=None) -> FlowResult:
        store = _get_store(self.hass, self._entry_id)
        items = store.get_items()
        if not items:
            return self.async_abort(reason="no_items")
        if user_input is not None:
            self._selected_id = user_input["item_id"]
            return await self.async_step_edit_item_details()
        options = [{"label": item[ATTR_NAME], "value": iid} for iid, item in items.items()]
        return self.async_show_form(
            step_id="edit_item",
            data_schema=vol.Schema({
                vol.Required("item_id"): selector.selector({"select": {"options": options}}),
            }),
        )

    # ── Edit — Step 2: edit fields ────────────────────────────────────────────

    async def async_step_edit_item_details(self, user_input=None) -> FlowResult:
        store = _get_store(self.hass, self._entry_id)
        errors = {}
        if user_input is not None:
            name = user_input.get(ATTR_NAME, "").strip()
            if not name:
                errors[ATTR_NAME] = "name_required"
            else:
                await store.async_update_item(
                    item_id=self._selected_id,
                    name=name,
                    image=user_input.get(ATTR_IMAGE, "").strip(),
                    quantity=float(user_input.get("quantity", 0)),
                    unit=user_input.get("unit", "").strip(),
                )
                return self.async_create_entry(title="", data={})
        current = store.get_item(self._selected_id) or {}
        return self.async_show_form(
            step_id="edit_item_details",
            data_schema=_item_schema(current),
            errors=errors,
        )

    # ── Delete ────────────────────────────────────────────────────────────────

    async def async_step_delete_item(self, user_input=None) -> FlowResult:
        store = _get_store(self.hass, self._entry_id)
        items = store.get_items()
        if not items:
            return self.async_abort(reason="no_items")
        errors = {}
        if user_input is not None:
            if user_input.get("confirm"):
                await store.async_delete_item(user_input["item_id"])
                return self.async_create_entry(title="", data={})
            errors["confirm"] = "confirm_required"
        options = [{"label": item[ATTR_NAME], "value": iid} for iid, item in items.items()]
        return self.async_show_form(
            step_id="delete_item",
            data_schema=vol.Schema({
                vol.Required("item_id"): selector.selector({"select": {"options": options}}),
                vol.Required("confirm", default=False): selector.selector({"boolean": {}}),
            }),
            errors=errors,
            description_placeholders={"warning": "This cannot be undone."},
        )
