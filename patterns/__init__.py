"""
Universal Pattern Space - Power Consciousness Framework

A framework for defining, managing, and instantiating reusable consciousness patterns.
"""

from .base import Pattern
from .registry import PatternRegistry, pattern_registry

__version__ = "1.0.0"
__all__ = ["Pattern", "PatternRegistry", "pattern_registry"]
