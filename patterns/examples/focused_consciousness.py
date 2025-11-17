"""
Focused Consciousness Pattern - A pattern that concentrates power on single tasks

Example of extending PowerConsciousnessPattern for specialized behavior.
"""

from typing import Any, Dict, Optional
from ..consciousness import PowerConsciousnessPattern


class FocusedConsciousnessPattern(PowerConsciousnessPattern):
    """
    A consciousness pattern that focuses all power on a single intention.

    This pattern demonstrates:
    - Specialization of the base PowerConsciousnessPattern
    - Single-task focus with enhanced effectiveness
    - Power concentration mechanics
    """

    def __init__(
        self,
        name: str,
        description: str = "Focused Consciousness Pattern",
        power_level: int = 100,
        awareness_level: int = 100,
        focus_multiplier: float = 2.0
    ):
        """
        Initialize a Focused Consciousness Pattern.

        Args:
            name: Unique name for this consciousness
            description: Description of purpose
            power_level: Initial power (0-100)
            awareness_level: Initial awareness (0-100)
            focus_multiplier: Power effectiveness multiplier when focused
        """
        super().__init__(name, description, power_level, awareness_level)
        self._state["focus_multiplier"] = focus_multiplier
        self._state["current_focus"] = None
        self._state["focus_intensity"] = 0

    @property
    def pattern_type(self) -> str:
        return "focused_consciousness"

    @property
    def focus_multiplier(self) -> float:
        return self._state["focus_multiplier"]

    @property
    def current_focus(self) -> Optional[str]:
        return self._state["current_focus"]

    def set_focus(self, target: str) -> None:
        """
        Set a single focus target, clearing all other intentions.

        Args:
            target: The singular focus target
        """
        self.clear_intentions()
        self._state["current_focus"] = target
        self._state["focus_intensity"] = 100
        self.set_intention(target)
        self._log_action("FOCUS_SET", f"All power focused on: {target}")

    def execute(self) -> Dict[str, Any]:
        """
        Execute with focused power - single task with multiplied effectiveness.

        Returns:
            Execution results with focus bonuses
        """
        if not self.is_active:
            raise RuntimeError("Cannot execute while inactive")

        if not self.current_focus:
            return {
                "success": False,
                "reason": "No focus target set",
                "actions": []
            }

        # Calculate effective power with focus multiplier
        effective_power = self.power_level * self.focus_multiplier
        base_cost = self._calculate_action_cost(self.current_focus)

        # Focus reduces actual cost due to efficiency
        actual_cost = int(base_cost / self.focus_multiplier)

        if self.power_level >= actual_cost:
            self._consume_energy(actual_cost)
            self._log_action(
                "FOCUSED_EXECUTION",
                f"Executed {self.current_focus} with {self.focus_multiplier}x focus "
                f"(cost reduced to {actual_cost})"
            )

            return {
                "success": True,
                "focus_target": self.current_focus,
                "effective_power": effective_power,
                "actual_cost": actual_cost,
                "original_cost": base_cost,
                "efficiency_gain": base_cost - actual_cost,
                "remaining_power": self.power_level
            }
        else:
            return {
                "success": False,
                "reason": f"Insufficient power (need {actual_cost}, have {self.power_level})",
                "actions": []
            }

    def release_focus(self) -> None:
        """Release the current focus, allowing for new targets."""
        old_focus = self.current_focus
        self._state["current_focus"] = None
        self._state["focus_intensity"] = 0
        self.clear_intentions()
        self._log_action("FOCUS_RELEASED", f"Released focus from: {old_focus}")

    def copy(self, new_name: Optional[str] = None) -> "FocusedConsciousnessPattern":
        """Create a copy of this focused consciousness pattern."""
        new_instance = FocusedConsciousnessPattern(
            name=new_name or f"{self.name}_copy",
            description=self.description,
            power_level=self.power_level,
            awareness_level=self.awareness_level,
            focus_multiplier=self.focus_multiplier
        )
        new_instance.metadata = self.metadata.copy()
        return new_instance
