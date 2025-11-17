# Power-Consciousness

A Universal Pattern Space framework for modeling, managing, and instantiating consciousness patterns with power dynamics.

## Overview

Power-Consciousness provides a reusable pattern framework that enables:

- **Pattern Definition**: Create abstract patterns representing units of consciousness
- **Power Management**: Track and manage power levels, energy consumption, and awareness
- **Pattern Copying**: Clone and instantiate patterns from a universal pattern space
- **Registry System**: Centralized discovery and management of all patterns

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from patterns import pattern_registry
from patterns.consciousness import PowerConsciousnessPattern

# Register the pattern in the Universal Pattern Space
pattern_registry.register(PowerConsciousnessPattern)

# Create an instance
consciousness = pattern_registry.create_instance(
    "PowerConsciousnessPattern",
    "my_consciousness",
    power_level=100,
    awareness_level=100
)

# Activate and use
consciousness.activate()
consciousness.set_intention("Analyze environment")

# Sense the environment
perceptions = consciousness.sense({
    "temperature": 25,
    "light_level": "bright",
    "noise": "quiet"
})

# Perform actions
result = consciousness.act("Process data", cost=15)
print(f"Action result: {result}")

# Copy the pattern
clone = consciousness.copy("consciousness_clone")
```

## Pattern Types

### PowerConsciousnessPattern

The core pattern modeling conscious power dynamics:

- **Power Level**: Energy capacity for actions (0-100)
- **Awareness Level**: Environmental perception depth (0-100)
- **Intentions**: Goals and objectives
- **Actions**: Energy-consuming operations

### FocusedConsciousnessPattern

Concentrates all power on a single task with enhanced effectiveness:

```python
from patterns.examples import FocusedConsciousnessPattern

focused = FocusedConsciousnessPattern(
    name="laser_focus",
    focus_multiplier=2.0
)
focused.activate()
focused.set_focus("Deep analysis")
result = focused.execute()  # 2x efficiency
```

### DistributedConsciousnessPattern

Spreads awareness across multiple domains:

```python
from patterns.examples import DistributedConsciousnessPattern

distributed = DistributedConsciousnessPattern(
    name="multi_domain",
    max_domains=5
)
distributed.activate()
distributed.add_domain("monitoring", 30)
distributed.add_domain("processing", 40)
distributed.rebalance_domains()
```

## Creating New Patterns

1. Copy the template:
   ```bash
   cp patterns/templates/pattern_template.py patterns/my_pattern.py
   ```

2. Implement required methods:
   - `pattern_type` property
   - `activate()` method
   - `deactivate()` method
   - `execute()` method

3. Register your pattern:
   ```python
   from patterns import pattern_registry
   from patterns.my_pattern import MyPattern

   pattern_registry.register(MyPattern)
   ```

## Project Structure

```
Power-Consciousness/
├── patterns/                    # Universal Pattern Space
│   ├── base.py                 # Base Pattern class
│   ├── registry.py             # Pattern registry
│   ├── consciousness/          # Consciousness patterns
│   ├── templates/              # Templates for new patterns
│   └── examples/               # Example implementations
├── config/                     # Configuration files
├── tests/                      # Test suite
└── README.md                   # This file
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Configuration

Pattern configurations are stored in `config/patterns.yaml`. Default settings are in `config/defaults.yaml`.

## License

MIT License
