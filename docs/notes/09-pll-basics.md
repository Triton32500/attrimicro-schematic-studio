# Phase-Locked Loop (PLL): Locking Frequency and Phase

*Analog IC Design - Medium*

---

## What it does

A PLL synchronizes the phase (and frequency) of an output oscillator to a reference signal. Used for clock generation, frequency synthesis, and carrier recovery.

## Architecture

```
  Ref --[PFD]--+--[LF]--+--[VCO]--> Out
               |         |      |
               +---------+      +-- (feedback divider N)
```

- **PFD**: Phase-Frequency Detector (compares ref and feedback).
- **LF**: Loop Filter (low-pass, sets dynamics).
- **VCO**: Voltage-Controlled Oscillator.
- **Divider**: divides output by N for feedback.

## Key equations

VCO frequency:

\[
f_{VCO} = f_0 + K_{VCO} \cdot V_{ctrl}
\]

Lock condition: \(f_{out} = N \cdot f_{ref}\).

Loop bandwidth (approximate, for a simple first-order/second-order loop):

\[
\omega_n \approx \sqrt{\frac{K_{VCO} \cdot I_{CP}}{2\pi \cdot C \cdot N}}
\]

Damping factor:

\[
\zeta \approx \frac{R}{2}\sqrt{\frac{C \cdot K_{VCO} \cdot I_{CP}}{N \cdot 2\pi}}
\]

Phase noise (close-in, dominated by reference and loop):

\[
\mathcal{L}_{out}(\Delta f) \approx \mathcal{L}_{ref}(\Delta f) + 20\log N \quad (\text{within bandwidth})
\]

## Electrical use case

- Clock multiplication in SoCs.
- RF frequency synthesis.
- Jitter reduction / clock recovery.

## Drawbacks

1. **Lock time**: depends on loop bandwidth; wide BW = fast lock but more noise.
2. **Phase noise**: trade-off between close-in and far-out.
3. **Stability**: loop filter design critical; underdamped = ringing.
4. **Spurs**: reference feedthrough creates spurs at \(f_{ref}\).

---

*References: Razavi, CMOS PLLs; Carusone/Johns & Martin.*

## Figures

**Figure:** Phase-Locked Loop (PLL): Locking Frequency and Phase block diagram

**What it shows:** Typical schematic of Phase-Locked Loop (PLL): Locking Frequency and Phase: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
