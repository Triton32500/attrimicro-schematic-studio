# Current Sense Amplifier: Measuring Current via a Shunt

*Electronic Circuits Study - Sensing*

## Overview
A current sense amplifier measures the voltage drop across a small shunt resistor and amplifies it to a usable level, enabling current monitoring.

## Key Equations
```
V_sense = I_load * R_shunt
V_out = A * V_sense (gain A)
Common-mode range = V_supply (high-side) or 0 (low-side)
Bandwidth ~ gm/(2*pi*C_load)
```

## Electrical Use Case
Battery management; motor control; overcurrent protection; power monitoring; DC-DC converters.

## Drawbacks
Shunt power loss (I^2*R); offset; CMRR; bandwidth; high-side needs level shifting.

## References
Current sense amplifier datasheets (TI, ADI).
"""

## Figures

**Figure:** Current Sense Amplifier: Measuring Current via a Shunt block diagram

**What it shows:** Typical schematic of Current Sense Amplifier: Measuring Current via a Shunt: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
