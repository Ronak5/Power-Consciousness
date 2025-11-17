"""
Pattern Registry - Central hub for pattern discovery and management

The registry is the gateway to the Universal Pattern Space, allowing patterns
to be registered, discovered, and instantiated.
"""

from typing import Dict, List, Optional, Type
from .base import Pattern


class PatternRegistry:
    """
    Central registry for all patterns in the Universal Pattern Space.

    Provides pattern registration, discovery, and instantiation capabilities.
    """

    def __init__(self):
        """Initialize an empty pattern registry."""
        self._patterns: Dict[str, Type[Pattern]] = {}
        self._instances: Dict[str, Pattern] = {}

    def register(self, pattern_class: Type[Pattern], name: Optional[str] = None) -> None:
        """
        Register a pattern class in the Universal Pattern Space.

        Args:
            pattern_class: The pattern class to register
            name: Optional custom name (defaults to class name)
        """
        if not issubclass(pattern_class, Pattern):
            raise TypeError(f"{pattern_class} must be a subclass of Pattern")

        pattern_name = name or pattern_class.__name__
        self._patterns[pattern_name] = pattern_class

    def unregister(self, name: str) -> None:
        """
        Remove a pattern from the registry.

        Args:
            name: Name of the pattern to remove
        """
        if name in self._patterns:
            del self._patterns[name]

    def get_pattern_class(self, name: str) -> Type[Pattern]:
        """
        Retrieve a registered pattern class by name.

        Args:
            name: Name of the pattern class

        Returns:
            The pattern class

        Raises:
            KeyError: If pattern is not registered
        """
        if name not in self._patterns:
            raise KeyError(f"Pattern '{name}' not found in Universal Pattern Space")
        return self._patterns[name]

    def create_instance(self, pattern_name: str, instance_name: str, **kwargs) -> Pattern:
        """
        Create a new instance of a registered pattern.

        Args:
            pattern_name: Name of the registered pattern class
            instance_name: Name for the new instance
            **kwargs: Additional arguments for pattern initialization

        Returns:
            A new pattern instance
        """
        pattern_class = self.get_pattern_class(pattern_name)
        instance = pattern_class(name=instance_name, **kwargs)
        self._instances[instance.id] = instance
        return instance

    def copy_pattern(self, source_instance: Pattern, new_name: str) -> Pattern:
        """
        Create a copy of an existing pattern instance.

        Args:
            source_instance: The pattern instance to copy
            new_name: Name for the new copy

        Returns:
            A new pattern instance copied from the source
        """
        new_instance = source_instance.copy(new_name)
        self._instances[new_instance.id] = new_instance
        return new_instance

    def list_patterns(self) -> List[str]:
        """
        List all registered pattern classes.

        Returns:
            List of pattern names
        """
        return list(self._patterns.keys())

    def list_instances(self) -> List[Pattern]:
        """
        List all active pattern instances.

        Returns:
            List of pattern instances
        """
        return list(self._instances.values())

    def get_instance(self, instance_id: str) -> Pattern:
        """
        Retrieve a pattern instance by ID.

        Args:
            instance_id: UUID of the instance

        Returns:
            The pattern instance
        """
        if instance_id not in self._instances:
            raise KeyError(f"Instance '{instance_id}' not found")
        return self._instances[instance_id]

    def clear_instances(self) -> None:
        """Remove all pattern instances from the registry."""
        for instance in self._instances.values():
            if instance.is_active:
                instance.deactivate()
        self._instances.clear()

    def __len__(self) -> int:
        return len(self._patterns)

    def __contains__(self, name: str) -> bool:
        return name in self._patterns

    def __repr__(self) -> str:
        return f"<PatternRegistry(patterns={len(self._patterns)}, instances={len(self._instances)})>"


# Global registry instance - the Universal Pattern Space
pattern_registry = PatternRegistry()
