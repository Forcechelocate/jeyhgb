# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Indicator registry and dispatcher for the OpenAlgo `ta` library."""

from .registry import (
    CATEGORIES,
    REGISTRY,
    IndicatorSpec,
    ParamSpec,
    get_spec,
    list_specs,
    validate_registry,
)

__all__ = [
    "CATEGORIES",
    "REGISTRY",
    "IndicatorSpec",
    "ParamSpec",
    "get_spec",
    "list_specs",
    "validate_registry",
]
