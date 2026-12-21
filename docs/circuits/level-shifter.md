# Level Shifter: Bridging Voltage Domains

*Electronic Circuits Study - Interface*

## Overview
A level shifter translates a signal from one voltage domain to another, enabling communication between blocks with different supply voltages.

## Key Equations
```
V_out_high = V_DD_high (when input high)
V_out_low = 0 (when input low)
Delay ~ (C_load * V_DD_high) / I_drive
```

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
