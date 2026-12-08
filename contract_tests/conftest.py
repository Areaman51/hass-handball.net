"""Independent, isolated stub harness; no HA Core instance or external HTTP."""
import importlib
import os
import sys
from pathlib import Path
from dataclasses import dataclass
from types import ModuleType

EXPORT = os.environ.get('REVIEW_EXPORT', str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, EXPORT)
importlib.import_module('tests.conftest')

import homeassistant.helpers.update_coordinator as uc

class CoordinatorEntity:
    def __init__(self, coordinator):
        self.coordinator = coordinator

uc.CoordinatorEntity = CoordinatorEntity

# Import-only registry stubs; registry methods are never called in this review.
for name in ['device_registry', 'entity_registry']:
    module = ModuleType('homeassistant.helpers.' + name)
    if name == 'device_registry':
        module.DeviceInfo = dict
    sys.modules[module.__name__] = module

class BinarySensorEntity:
    pass

binary = ModuleType('homeassistant.components.binary_sensor')
binary.BinarySensorEntity = BinarySensorEntity
sys.modules[binary.__name__] = binary

class CalendarEntity:
    pass

@dataclass
class CalendarEvent:
    summary: str
    start: object
    end: object
    description: str = ''
    location: str = ''

calendar = ModuleType('homeassistant.components.calendar')
calendar.CalendarEntity = CalendarEntity
calendar.CalendarEvent = CalendarEvent
sys.modules[calendar.__name__] = calendar
