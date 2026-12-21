# Analog Multiplexer: Selecting Among Many Signals

*Electronic Circuits Study - Interface*

## Overview
An analog multiplexer (mux) routes one of several analog inputs to a common output under digital control.

## Key Equations
$$
R_{on} = channel resistance (ohms)
C_{off} = off-capacitance (pF)
Bandwidth ~ 1/(2*pi*R_{on}*C_{load})
Crosstalk ~ 20*log(C_{off}/C_{on}) dB
$$

## Electrical Use Case
Data acquisition systems; sensor arrays; ADC input selection; test equipment.

## Drawbacks
On-resistance causes gain error; charge injection; crosstalk; bandwidth limits; leakage.

## References
Analog mux datasheets (TI, ADI).
"""

## Figures

**Figure:** Analog Multiplexer: Selecting Among Many Signals block diagram

**What it shows:** Typical schematic of Analog Multiplexer: Selecting Among Many Signals: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
