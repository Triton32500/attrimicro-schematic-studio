# Level Shifter: Bridging Voltage Domains

*Electronic Circuits Study - Interface*

## Overview
A level shifter translates a signal from one voltage domain to another, enabling communication between blocks with different supply voltages.

## Key Equations
$$
V_{out}_high = V_{DD}_high (when input high)
V_{out}_low = 0 (when input low)
Delay ~ (C_{load} * V_{DD}_high) / I_{drive}
$$

## Electrical Use Case
Multi-voltage SoCs; I/O pads; mixed-signal interfaces; power gating.

## Drawbacks
Static power in some topologies; speed limited by load; contention during transition; area.

## References
Level shifter design; multi-voltage design guides.
"""

## Figures

**Figure:** Level Shifter: Bridging Voltage Domains block diagram

**What it shows:** Typical schematic of Level Shifter: Bridging Voltage Domains: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
