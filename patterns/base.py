"""
Base Pattern Class - The foundation of the Universal Pattern Space

All patterns in the Power-Consciousness framework inherit from this base class.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, Dict, Optional
import uuid


class Pattern(ABC):
    """
    Abstract base class for all patterns in the Universal Pattern Space.

    A Pattern represents a reusable unit of consciousness that can be:
    - Activated and deactivated
    - Configured with parameters
    - Composed with other patterns
    - Copied and instantiated
    """

    def __init__(self, name: str, description: str = ""):
        """
        Initialize a new pattern.

        Args:
            name: Unique identifier for this pattern instance
            description: Human-readable description of the pattern's purpose
        """
        self.id = str(uuid.uuid4())
        self.name = name
        self.description = description
        self.created_at = datetime.utcnow()
        self.is_active = False
        self.metadata: Dict[str, Any] = {}
        self._state: Dict[str, Any] = {}

    @property
    @abstractmethod
    def pattern_type(self) -> str:
        """Return the type/category of this pattern."""
        pass

    @abstractmethod
    def activate(self) -> None:
        """
        Activate this pattern, making it ready for use.

        This method should initialize any resources needed and set is_active to True.
        """
        pass

    @abstractmethod
    def deactivate(self) -> None:
        """
        Deactivate this pattern, releasing resources.

        This method should clean up and set is_active to False.
        """
        pass

    @abstractmethod
    def execute(self) -> Any:
        """
        Execute the core behavior of this pattern.

        Returns:
            The result of pattern execution
        """
        pass

    def configure(self, **kwargs) -> "Pattern":
        """
        Configure this pattern with additional parameters.

        Args:
            **kwargs: Configuration key-value pairs

        Returns:
            Self for method chaining
        """
        self.metadata.update(kwargs)
        return self

    def get_state(self) -> Dict[str, Any]:
        """
        Get the current internal state of the pattern.

        Returns:
            Dictionary containing the pattern's state
        """
        return {
            "id": self.id,
            "name": self.name,
            "type": self.pattern_type,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
            "metadata": self.metadata,
            "internal_state": self._state
        }

    def copy(self, new_name: Optional[str] = None) -> "Pattern":
        """
        Create a copy of this pattern.

        Args:
            new_name: Optional new name for the copy

        Returns:
            A new instance of this pattern
        """
        new_instance = self.__class__(
            name=new_name or f"{self.name}_copy",
            description=self.description
        )
        new_instance.metadata = self.metadata.copy()
        new_instance._state = self._state.copy()
        return new_instance

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(name='{self.name}', type='{self.pattern_type}', active={self.is_active})>"

    def __str__(self) -> str:
        return f"{self.name} [{self.pattern_type}]"
