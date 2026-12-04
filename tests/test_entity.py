"""Tests for the device metadata Dimsome attaches to its entities."""

from __future__ import annotations

import dataclasses

import pytest
from homeassistant.helpers.device_registry import DeviceInfo

from custom_components.dimsome.const import DOMAIN
from custom_components.dimsome.entity import light_device_info


@pytest.mark.skipif(
    not dataclasses.is_dataclass(DeviceInfo),
    reason="DeviceInfo is a TypedDict on this Home Assistant version",
)
def test_light_device_info_is_a_device_info_dataclass() -> None:
    """Plain dicts are on their way out since device infos became dataclasses."""
    info = light_device_info("entry", "light.kitchen")

    assert isinstance(info, DeviceInfo)
    assert info.as_dict() == {
        "identifiers": {(DOMAIN, "entry", "light.kitchen")},
        "name": "light.kitchen",
    }
