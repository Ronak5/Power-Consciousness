"""
Tests for the Universal Pattern Space

Run with: python -m pytest tests/
"""

import pytest
from patterns.base import Pattern
from patterns.registry import PatternRegistry, pattern_registry
from patterns.consciousness import PowerConsciousnessPattern
from patterns.examples import FocusedConsciousnessPattern, DistributedConsciousnessPattern


class TestPatternRegistry:
    """Tests for the pattern registry system."""

    def setup_method(self):
        """Set up a fresh registry for each test."""
        self.registry = PatternRegistry()

    def test_register_pattern(self):
        """Test registering a pattern class."""
        self.registry.register(PowerConsciousnessPattern)
        assert "PowerConsciousnessPattern" in self.registry
        assert len(self.registry) == 1

    def test_register_with_custom_name(self):
        """Test registering a pattern with a custom name."""
        self.registry.register(PowerConsciousnessPattern, "CustomName")
        assert "CustomName" in self.registry
        assert "PowerConsciousnessPattern" not in self.registry

    def test_create_instance(self):
        """Test creating a pattern instance."""
        self.registry.register(PowerConsciousnessPattern)
        instance = self.registry.create_instance(
            "PowerConsciousnessPattern",
            "test_instance"
        )
        assert instance.name == "test_instance"
        assert isinstance(instance, PowerConsciousnessPattern)

    def test_list_patterns(self):
        """Test listing registered patterns."""
        self.registry.register(PowerConsciousnessPattern)
        self.registry.register(FocusedConsciousnessPattern)
        patterns = self.registry.list_patterns()
        assert len(patterns) == 2
        assert "PowerConsciousnessPattern" in patterns
        assert "FocusedConsciousnessPattern" in patterns

    def test_copy_pattern(self):
        """Test copying a pattern instance."""
        self.registry.register(PowerConsciousnessPattern)
        original = self.registry.create_instance(
            "PowerConsciousnessPattern",
            "original"
        )
        copy = self.registry.copy_pattern(original, "copy")
        assert copy.name == "copy"
        assert copy.id != original.id


class TestPowerConsciousnessPattern:
    """Tests for the PowerConsciousnessPattern."""

    def setup_method(self):
        """Create a fresh pattern for each test."""
        self.pattern = PowerConsciousnessPattern(
            name="test_consciousness",
            power_level=100,
            awareness_level=100
        )

    def test_initialization(self):
        """Test pattern initialization."""
        assert self.pattern.name == "test_consciousness"
        assert self.pattern.power_level == 100
        assert self.pattern.awareness_level == 100
        assert self.pattern.is_active is False

    def test_activation(self):
        """Test activating the pattern."""
        self.pattern.activate()
        assert self.pattern.is_active is True
        assert self.pattern.perceptions["self_aware"] is True

    def test_deactivation(self):
        """Test deactivating the pattern."""
        self.pattern.activate()
        self.pattern.deactivate()
        assert self.pattern.is_active is False
        assert self.pattern.perceptions["self_aware"] is False

    def test_sense_environment(self):
        """Test sensing the environment."""
        self.pattern.activate()
        env = {"temperature": 25, "light": "bright", "noise": "quiet"}
        perceptions = self.pattern.sense(env)
        assert "temperature" in perceptions
        assert self.pattern.power_level < 100  # Energy consumed

    def test_set_intention(self):
        """Test setting intentions."""
        self.pattern.set_intention("Analyze data")
        assert "Analyze data" in self.pattern.intentions
        assert len(self.pattern.intentions) == 1

    def test_act(self):
        """Test performing an action."""
        self.pattern.activate()
        result = self.pattern.act("Move forward", cost=15)
        assert result["success"] is True
        assert result["cost"] == 15
        assert self.pattern.power_level == 85

    def test_act_insufficient_power(self):
        """Test action with insufficient power."""
        self.pattern.activate()
        self.pattern._state["power_level"] = 5
        result = self.pattern.act("Heavy lift", cost=20)
        assert result["success"] is False
        assert "Insufficient power" in result["reason"]

    def test_recharge(self):
        """Test recharging power."""
        self.pattern._state["power_level"] = 50
        new_level = self.pattern.recharge(30)
        assert new_level == 80
        assert self.pattern.power_level == 80

    def test_recharge_max_cap(self):
        """Test that recharge doesn't exceed 100."""
        self.pattern._state["power_level"] = 90
        new_level = self.pattern.recharge(50)
        assert new_level == 100

    def test_copy_pattern(self):
        """Test copying the pattern."""
        self.pattern.set_intention("Test intention")
        copy = self.pattern.copy("copy_name")
        assert copy.name == "copy_name"
        assert copy.power_level == self.pattern.power_level
        assert "Test intention" in copy.intentions
        assert copy.id != self.pattern.id

    def test_action_history(self):
        """Test that actions are logged."""
        self.pattern.activate()
        self.pattern.act("Test action")
        history = self.pattern.get_action_history()
        assert len(history) >= 2  # Activation + action
        assert any(h["type"] == "ACTION" for h in history)


class TestFocusedConsciousnessPattern:
    """Tests for the FocusedConsciousnessPattern."""

    def setup_method(self):
        """Create a fresh focused pattern for each test."""
        self.pattern = FocusedConsciousnessPattern(
            name="focused_test",
            focus_multiplier=2.0
        )

    def test_set_focus(self):
        """Test setting focus on a single target."""
        self.pattern.set_focus("Deep analysis")
        assert self.pattern.current_focus == "Deep analysis"
        assert len(self.pattern.intentions) == 1

    def test_focused_execution_efficiency(self):
        """Test that focused execution is more efficient."""
        self.pattern.activate()
        self.pattern.set_focus("Short task")
        result = self.pattern.execute()
        assert result["success"] is True
        assert result["efficiency_gain"] > 0
        assert result["actual_cost"] < result["original_cost"]

    def test_release_focus(self):
        """Test releasing focus."""
        self.pattern.set_focus("Target")
        self.pattern.release_focus()
        assert self.pattern.current_focus is None
        assert len(self.pattern.intentions) == 0


class TestDistributedConsciousnessPattern:
    """Tests for the DistributedConsciousnessPattern."""

    def setup_method(self):
        """Create a fresh distributed pattern for each test."""
        self.pattern = DistributedConsciousnessPattern(
            name="distributed_test",
            max_domains=3
        )

    def test_add_domain(self):
        """Test adding a domain."""
        result = self.pattern.add_domain("monitoring", 30)
        assert result is True
        assert "monitoring" in self.pattern.active_domains
        assert self.pattern.active_domains["monitoring"] == 30

    def test_max_domains_limit(self):
        """Test that max domains is enforced."""
        self.pattern.add_domain("domain1", 20)
        self.pattern.add_domain("domain2", 20)
        self.pattern.add_domain("domain3", 20)
        result = self.pattern.add_domain("domain4", 20)
        assert result is False
        assert len(self.pattern.active_domains) == 3

    def test_rebalance_domains(self):
        """Test rebalancing power across domains."""
        self.pattern.add_domain("d1", 10)
        self.pattern.add_domain("d2", 30)
        self.pattern.add_domain("d3", 50)
        new_allocation = self.pattern.rebalance_domains()
        # All domains should have equal power
        values = list(new_allocation.values())
        assert all(v == values[0] for v in values)

    def test_distributed_execution(self):
        """Test executing across multiple domains."""
        self.pattern.activate()
        self.pattern.add_domain("sensor", 30)
        self.pattern.add_domain("processor", 30)
        result = self.pattern.execute()
        assert result["success"] is True
        assert len(result["domain_results"]) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
