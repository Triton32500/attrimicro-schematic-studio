# Current Sense Amplifier: Measuring Current via a Shunt

*Electronic Circuits Study - Sensing*

## Overview
A current sense amplifier measures the voltage drop across a small shunt resistor and amplifies it to a usable level, enabling current monitoring.

## Key Equations
$$
V_{sense} = I_{load} * R_{shunt}
V_{out} = A * V_{sense} (gain A)
Common-mode range = V_{supply} (high-side) or 0 (low-side)
Bandwidth ~ gm/(2*pi*C_{load})
$$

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
