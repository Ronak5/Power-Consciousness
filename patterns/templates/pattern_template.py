"""
Pattern Template - Copy this file to create a new pattern

Instructions:
1. Copy this file to your desired location
2. Rename the class to match your pattern
3. Implement all abstract methods
4. Register your pattern with the universal pattern space
"""

from typing import Any, Dict, Optional
from ..base import Pattern


class MyCustomPattern(Pattern):
    """
    Template for creating a new pattern.

    Replace this docstring with a description of your pattern's purpose
    and behavior.
    """

    def __init__(self, name: str, description: str = "Custom Pattern"):
        """
        Initialize your custom pattern.

        Args:
            name: Unique name for this pattern instance
            description: Human-readable description
        """
        super().__init__(name, description)
        # Add your custom initialization here
        self._state["custom_field"] = None

    @property
    def pattern_type(self) -> str:
        """Return the type of this pattern."""
        return "custom"  # Change this to your pattern type

    def activate(self) -> None:
        """
        Activate this pattern.

        Initialize any resources and set self.is_active = True
        """
        if self.is_active:
            return
        # Add activation logic here
        self.is_active = True

    def deactivate(self) -> None:
        """
        Deactivate this pattern.

        Clean up resources and set self.is_active = False
        """
        if not self.is_active:
            return
        # Add deactivation logic here
        self.is_active = False

    def execute(self) -> Any:
        """
        Execute the core behavior of this pattern.

        Returns:
            The result of pattern execution
        """
        if not self.is_active:
            raise RuntimeError("Pattern must be activated before execution")
        # Implement your pattern's main behavior here
        return {"status": "executed", "result": "success"}

    def copy(self, new_name: Optional[str] = None) -> "MyCustomPattern":
        """
        Create a copy of this pattern.

        Args:
            new_name: Optional new name for the copy

        Returns:
            A new instance of this pattern
        """
        new_instance = MyCustomPattern(
            name=new_name or f"{self.name}_copy",
            description=self.description
        )
        new_instance.metadata = self.metadata.copy()
        new_instance._state = self._state.copy()
        return new_instance


# Example usage:
if __name__ == "__main__":
    from ..registry import pattern_registry

    # Register the pattern
    pattern_registry.register(MyCustomPattern)

    # Create an instance
    pattern = pattern_registry.create_instance(
        "MyCustomPattern",
        "my_instance",
        description="My first pattern"
    )

    # Activate and execute
    pattern.activate()
    result = pattern.execute()
    print(f"Result: {result}")

    # Copy the pattern
    copy = pattern.copy("my_copy")
    print(f"Copy: {copy}")
