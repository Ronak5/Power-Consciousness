"""
Power Consciousness Pattern - The core pattern for modeling conscious power dynamics

This pattern represents a conscious entity with power capacity, awareness, and the
ability to sense and act within its environment.
"""

from typing import Any, Dict, List, Optional
from ..base import Pattern


class PowerConsciousnessPattern(Pattern):
    """
    A pattern representing conscious power - the ability to be aware,
    sense the environment, and take purposeful action.

    Attributes:
        power_level: Current power capacity (0-100)
        awareness_level: Level of environmental awareness (0-100)
        intentions: List of current intentions/goals
        perceptions: Current sensory perceptions
    """

    def __init__(
        self,
        name: str,
        description: str = "Power Consciousness Pattern",
        power_level: int = 100,
        awareness_level: int = 100
    ):
        """
        Initialize a Power Consciousness Pattern.

        Args:
            name: Unique name for this consciousness instance
            description: Description of this consciousness's purpose
            power_level: Initial power capacity (0-100)
            awareness_level: Initial awareness level (0-100)
        """
        super().__init__(name, description)
        self._state["power_level"] = max(0, min(100, power_level))
        self._state["awareness_level"] = max(0, min(100, awareness_level))
        self._state["intentions"] = []
        self._state["perceptions"] = {}
        self._state["action_history"] = []
        self._state["energy_consumed"] = 0

    @property
    def pattern_type(self) -> str:
        return "power_consciousness"

    @property
    def power_level(self) -> int:
        return self._state["power_level"]

    @property
    def awareness_level(self) -> int:
        return self._state["awareness_level"]

    @property
    def intentions(self) -> List[str]:
        return self._state["intentions"]

    @property
    def perceptions(self) -> Dict[str, Any]:
        return self._state["perceptions"]

    def activate(self) -> None:
        """
        Activate this consciousness pattern.

        Initializes awareness and prepares the pattern for sensing and acting.
        """
        if self.is_active:
            return

        self.is_active = True
        self._state["perceptions"]["self_aware"] = True
        self._state["perceptions"]["activation_time"] = self.created_at.isoformat()
        self._log_action("ACTIVATED", f"Consciousness activated with power level {self.power_level}")

    def deactivate(self) -> None:
        """
        Deactivate this consciousness pattern.

        Clears perceptions and releases resources.
        """
        if not self.is_active:
            return

        self._log_action("DEACTIVATED", "Consciousness deactivated")
        self.is_active = False
        self._state["perceptions"]["self_aware"] = False

    def sense(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """
        Sense and perceive the environment.

        Args:
            environment: Dictionary representing the current environment

        Returns:
            Filtered perceptions based on awareness level
        """
        if not self.is_active:
            raise RuntimeError("Cannot sense while inactive")

        # Higher awareness = more detailed perception
        perception_depth = self.awareness_level / 100.0

        perceptions = {}
        for key, value in environment.items():
            # Simulate awareness filtering
            if perception_depth > 0.5 or isinstance(value, (str, int, float, bool)):
                perceptions[key] = value

        self._state["perceptions"].update(perceptions)
        self._consume_energy(5)  # Sensing costs energy
        self._log_action("SENSED", f"Perceived {len(perceptions)} environmental factors")

        return perceptions

    def set_intention(self, intention: str) -> None:
        """
        Set a new intention or goal for this consciousness.

        Args:
            intention: Description of the intention
        """
        if intention not in self._state["intentions"]:
            self._state["intentions"].append(intention)
            self._log_action("INTENTION_SET", f"New intention: {intention}")

    def clear_intentions(self) -> None:
        """Clear all current intentions."""
        self._state["intentions"] = []
        self._log_action("INTENTIONS_CLEARED", "All intentions cleared")

    def execute(self) -> Dict[str, Any]:
        """
        Execute the primary behavior based on current state and intentions.

        Returns:
            Result of the execution including actions taken
        """
        if not self.is_active:
            raise RuntimeError("Cannot execute while inactive")

        if self.power_level <= 0:
            return {
                "success": False,
                "reason": "Insufficient power",
                "actions": []
            }

        actions_taken = []
        for intention in self._state["intentions"]:
            action_cost = self._calculate_action_cost(intention)
            if self.power_level >= action_cost:
                actions_taken.append({
                    "intention": intention,
                    "cost": action_cost,
                    "result": f"Executed: {intention}"
                })
                self._consume_energy(action_cost)
                self._log_action("EXECUTED", f"Fulfilled intention: {intention}")
            else:
                self._log_action("INSUFFICIENT_POWER", f"Cannot fulfill: {intention}")

        return {
            "success": len(actions_taken) > 0,
            "actions": actions_taken,
            "remaining_power": self.power_level,
            "energy_consumed": self._state["energy_consumed"]
        }

    def act(self, action: str, cost: int = 10) -> Dict[str, Any]:
        """
        Perform a specific action.

        Args:
            action: Description of the action to perform
            cost: Energy cost of the action

        Returns:
            Result of the action
        """
        if not self.is_active:
            raise RuntimeError("Cannot act while inactive")

        if self.power_level < cost:
            return {
                "success": False,
                "action": action,
                "reason": f"Insufficient power (need {cost}, have {self.power_level})"
            }

        self._consume_energy(cost)
        self._log_action("ACTION", f"{action} (cost: {cost})")

        return {
            "success": True,
            "action": action,
            "cost": cost,
            "remaining_power": self.power_level
        }

    def recharge(self, amount: int = 25) -> int:
        """
        Recharge power level.

        Args:
            amount: Amount of power to restore

        Returns:
            New power level
        """
        old_level = self.power_level
        self._state["power_level"] = min(100, self.power_level + amount)
        recharged = self.power_level - old_level
        self._log_action("RECHARGED", f"Power increased by {recharged} to {self.power_level}")
        return self.power_level

    def enhance_awareness(self, amount: int = 10) -> int:
        """
        Increase awareness level.

        Args:
            amount: Amount to increase awareness

        Returns:
            New awareness level
        """
        old_level = self.awareness_level
        self._state["awareness_level"] = min(100, self.awareness_level + amount)
        enhanced = self.awareness_level - old_level
        self._log_action("AWARENESS_ENHANCED", f"Awareness increased by {enhanced} to {self.awareness_level}")
        return self.awareness_level

    def get_action_history(self) -> List[Dict[str, Any]]:
        """
        Get the history of all actions taken by this consciousness.

        Returns:
            List of action records
        """
        return self._state["action_history"]

    def _consume_energy(self, amount: int) -> None:
        """
        Consume energy from the power level.

        Args:
            amount: Amount of energy to consume
        """
        self._state["power_level"] = max(0, self.power_level - amount)
        self._state["energy_consumed"] += amount

    def _calculate_action_cost(self, intention: str) -> int:
        """
        Calculate the energy cost for fulfilling an intention.

        Args:
            intention: The intention to estimate cost for

        Returns:
            Estimated energy cost
        """
        # Base cost + complexity factor
        base_cost = 10
        complexity = len(intention) // 10
        return base_cost + complexity

    def _log_action(self, action_type: str, details: str) -> None:
        """
        Log an action to the history.

        Args:
            action_type: Type of action
            details: Action details
        """
        from datetime import datetime
        self._state["action_history"].append({
            "timestamp": datetime.utcnow().isoformat(),
            "type": action_type,
            "details": details,
            "power_level": self.power_level,
            "awareness_level": self.awareness_level
        })

    def copy(self, new_name: Optional[str] = None) -> "PowerConsciousnessPattern":
        """
        Create a copy of this consciousness pattern.

        Args:
            new_name: Optional new name for the copy

        Returns:
            A new PowerConsciousnessPattern instance
        """
        new_instance = PowerConsciousnessPattern(
            name=new_name or f"{self.name}_copy",
            description=self.description,
            power_level=self.power_level,
            awareness_level=self.awareness_level
        )
        new_instance.metadata = self.metadata.copy()
        # Copy intentions but not history (new consciousness starts fresh)
        new_instance._state["intentions"] = self._state["intentions"].copy()
        return new_instance

    def __repr__(self) -> str:
        return (
            f"<PowerConsciousnessPattern(name='{self.name}', "
            f"power={self.power_level}, awareness={self.awareness_level}, "
            f"active={self.is_active})>"
        )
