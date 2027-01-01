"""Application integration metadata and readiness checks.

This package does not inject into games or alter their security/runtime settings.
"""
from .registry import get_integration, list_integrations, validate_registry

__all__ = ["get_integration", "list_integrations", "validate_registry"]
