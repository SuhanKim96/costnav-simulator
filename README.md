# CostNav Simulator

A Python-based economic simulator for delivery robot navigation, inspired by the
[CostNav paper](https://arxiv.org/abs/2511.20216) by WoRV / MAUM.AI.

## Overview

CostNav asks a question traditional navigation benchmarks ignore:

> "Is this robot actually profitable?"

This simulator reimplements CostNav's economic cost-revenue model in pure Python,
without requiring Isaac Sim or physical hardware. Instead of physics-based collision
simulation, it uses probability-based event modeling derived from the paper's results.

## How It Works

Each delivery episode simulates the following events:

```
Delivery starts
  → Timeout?     → Revenue = $0, refund issued
  → Food spill?  → Refund cost applied
  → Collision?   → AIS injury cost + repair cost applied
  → Electricity cost always applied
  → Profit = Revenue - Total OPEX
```

After N episodes, the simulator outputs a cost breakdown and break-even point (BEP)
analysis mirroring CostNav's evaluation structure.

## Cost Model

All cost parameters are sourced directly from the CostNav paper (Table 4):

| Parameter | Value | Source |
|-----------|-------|--------|
| Delivery revenue | $3.49/run | USC campus robot delivery app |
| Food refund cost | $31.93/run | Industry average order value |
| AIS0 injury cost | $380/event | NHTSA report |
| AIS1 injury cost | $8,487/event | NHTSA report |
| AIS2 injury cost | $60,464/event | NHTSA report |
| AIS3 injury cost | $261,200/event | NHTSA report |
| Electricity rate | $0.2704/kWh | U.S. EIA |
| Robot hardware | $8,000 | Segway E1 retail price |

Event probabilities are derived from CostNav's CANVAS baseline results (Table 5):

| Event | Probability | Source |
|-------|-------------|--------|
| Collision | 20% | CANVAS physical assistance rate |
| Food spill | 10% | CANVAS spoiled rate |
| Timeout | 0% | CANVAS timeout rate |

## Limitations

This simulator is a **simplified approximation** of CostNav's physics-based approach:

- CostNav uses Isaac Sim + PhysX to compute real collision impulse and delta-v
- This simulator uses probability-based event modeling instead
- Exact cost figures will differ from the paper's results
- AIS injury level is determined probabilistically, not from actual impact physics

## Usage

```bash
# Install dependencies
pip install typer pyyaml

# Run with default config (100 episodes, 4 workers)
python main.py

# Override episodes and workers
python main.py --episodes 500 --workers 8

# Use custom config
python main.py --config my_config.yaml
```

## Example Output

```
=======================================================
         COSTNAV SIMULATION REPORT
=======================================================

Episodes run:         100
Successful:           76 (76.0%)
Collisions:           17 (17.0%)
Food spills:          9 (9.0%)
Timeouts:             0 (0.0%)

--- Cost Breakdown (avg per run) ---
  Electricity:        $0.0027
  Service comp:       $2.87
  Pedestrian:         $68.40
  Repair:             $0.0112
  Total OPEX:         $71.29

--- Profitability ---
  Revenue/run:        $3.49
  Contribution margin:$-67.80/run
  Break-even point:   Never (negative contribution margin)

--- CAPEX ---
  Hardware:           $10,000.00
  Data collection:    $2,165.79
  Total CAPEX:        $12,165.79
=======================================================
```

## Project Structure

```
costnav-simulator/
├── config.yaml       # All cost parameters and simulation settings
├── cost_model.py     # Per-episode cost calculation logic
├── simulator.py      # Parallel episode runner
├── reporter.py       # Results aggregation and output
└── main.py           # CLI entry point (typer)
```

## References

- [CostNav Paper](https://arxiv.org/abs/2511.20216) — Seong et al., MAUM.AI / WoRV
- [CostNav GitHub](https://github.com/worv-ai/CostNav)
- [WoRV Tech Blog](https://worv.ghost.io)