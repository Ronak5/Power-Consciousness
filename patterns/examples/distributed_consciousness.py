"""
Distributed Consciousness Pattern - A pattern that spreads awareness across multiple domains

Example of extending PowerConsciousnessPattern for multi-tasking behavior.
"""

from typing import Any, Dict, List, Optional
from ..consciousness import PowerConsciousnessPattern


class DistributedConsciousnessPattern(PowerConsciousnessPattern):
    """
    A consciousness pattern that distributes power across multiple domains.

    This pattern demonstrates:
    - Multi-domain awareness
    - Parallel intention processing
    - Power distribution and load balancing
    """

    def __init__(
        self,
        name: str,
        description: str = "Distributed Consciousness Pattern",
        power_level: int = 100,
        awareness_level: int = 100,
        max_domains: int = 5
    ):
        """
        Initialize a Distributed Consciousness Pattern.

        Args:
            name: Unique name for this consciousness
            description: Description of purpose
            power_level: Initial power (0-100)
            awareness_level: Initial awareness (0-100)
            max_domains: Maximum number of concurrent domains
        """
        super().__init__(name, description, power_level, awareness_level)
        self._state["max_domains"] = max_domains
        self._state["domains"] = {}
        self._state["domain_allocation"] = {}

    @property
    def pattern_type(self) -> str:
        return "distributed_consciousness"

    @property
    def max_domains(self) -> int:
        return self._state["max_domains"]

    @property
    def active_domains(self) -> Dict[str, int]:
        return self._state["domains"]

    def add_domain(self, domain_name: str, power_allocation: int = 20) -> bool:
        """
        Add a new domain of awareness.

        Args:
            domain_name: Name of the domain
            power_allocation: Power allocated to this domain

        Returns:
            True if domain was added, False if limit reached
        """
        if len(self._state["domains"]) >= self.max_domains:
            self._log_action("DOMAIN_LIMIT", f"Cannot add {domain_name}, max domains reached")
            return False

        total_allocated = sum(self._state["domains"].values())
        if total_allocated + power_allocation > self.power_level:
            power_allocation = self.power_level - total_allocated

        if power_allocation <= 0:
            self._log_action("INSUFFICIENT_POWER", f"Cannot allocate power to {domain_name}")
            return False

        self._state["domains"][domain_name] = power_allocation
        self.set_intention(f"Monitor domain: {domain_name}")
        self._log_action(
            "DOMAIN_ADDED",
            f"Added domain {domain_name} with {power_allocation} power"
        )
        return True

    def remove_domain(self, domain_name: str) -> None:
        """
        Remove a domain from consciousness.

        Args:
            domain_name: Name of domain to remove
        """
        if domain_name in self._state["domains"]:
            freed_power = self._state["domains"].pop(domain_name)
            self._log_action(
                "DOMAIN_REMOVED",
                f"Removed domain {domain_name}, freed {freed_power} power"
            )

    def rebalance_domains(self) -> Dict[str, int]:
        """
        Redistribute power evenly across all domains.

        Returns:
            New domain allocations
        """
        if not self._state["domains"]:
            return {}

        num_domains = len(self._state["domains"])
        power_per_domain = self.power_level // num_domains

        for domain in self._state["domains"]:
            self._state["domains"][domain] = power_per_domain

        self._log_action(
            "DOMAINS_REBALANCED",
            f"Distributed {power_per_domain} power to each of {num_domains} domains"
        )
        return self._state["domains"]

    def execute(self) -> Dict[str, Any]:
        """
        Execute actions across all domains in parallel.

        Returns:
            Results from all domain executions
        """
        if not self.is_active:
            raise RuntimeError("Cannot execute while inactive")

        if not self._state["domains"]:
            return {
                "success": False,
                "reason": "No domains configured",
                "domain_results": {}
            }

        domain_results = {}
        total_cost = 0

        for domain_name, allocated_power in self._state["domains"].items():
            # Each domain operates with its allocated power
            action_cost = min(allocated_power // 2, 10)
            if self.power_level >= action_cost:
                self._consume_energy(action_cost)
                total_cost += action_cost
                domain_results[domain_name] = {
                    "success": True,
                    "allocated_power": allocated_power,
                    "cost": action_cost,
                    "status": f"Domain {domain_name} processed"
                }
            else:
                domain_results[domain_name] = {
                    "success": False,
                    "reason": "Insufficient global power"
                }

        self._log_action(
            "DISTRIBUTED_EXECUTION",
            f"Processed {len(domain_results)} domains, total cost: {total_cost}"
        )

        return {
            "success": any(r["success"] for r in domain_results.values()),
            "domain_results": domain_results,
            "total_cost": total_cost,
            "remaining_power": self.power_level
        }

    def get_domain_status(self) -> List[Dict[str, Any]]:
        """
        Get status of all active domains.

        Returns:
            List of domain status information
        """
        return [
            {
                "domain": name,
                "allocated_power": power,
                "percentage": (power / self.power_level * 100) if self.power_level > 0 else 0
            }
            for name, power in self._state["domains"].items()
        ]

    def copy(self, new_name: Optional[str] = None) -> "DistributedConsciousnessPattern":
        """Create a copy of this distributed consciousness pattern."""
        new_instance = DistributedConsciousnessPattern(
            name=new_name or f"{self.name}_copy",
            description=self.description,
            power_level=self.power_level,
            awareness_level=self.awareness_level,
            max_domains=self.max_domains
        )
        new_instance.metadata = self.metadata.copy()
        # Copy domain structure but not allocations
        new_instance._state["domains"] = {}
        return new_instance
