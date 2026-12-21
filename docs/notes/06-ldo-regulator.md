# Low-Dropout (LDO) Regulator: Clean Power from a Noisy Supply

*Analog IC Design - Medium*

---

## What it does

An LDO provides a stable output voltage \(V_{out}\) from an input \(V_{in}\) that may be only slightly higher (low dropout). It rejects supply noise and load transients.

## Architecture

```
  Vin --[pass transistor]--+-- Vout
                           |
                          (feedback divider)
                           |
                          error amp
                           |
                          (reference)
```

Pass transistor (usually PMOS for low dropout) acts as a variable resistor controlled by an error amplifier comparing \(V_{out}\) (divided) to a reference.

## Key equations

Dropout voltage:

\[
V_{DO} = V_{in,min} - V_{out} \approx I_{load} \cdot R_{DS,on}
\]

For a PMOS pass device:

\[
I_D = \frac{1}{2}\mu_p C_{ox}\frac{W}{L}(V_{SG}-V_{TH})^2
\]

so \(R_{DS,on} \approx 1/(g_m V_{OV})\).

Load regulation:

\[
\frac{\Delta V_{out}}{\Delta I_{load}} \approx \frac{1}{g_m \cdot A_{EA} \cdot \beta}
\]

where \(A_{EA}\) is error-amp gain and \(\beta\) is the feedback factor.

Power supply rejection ratio (PSRR) at low frequency:

\[
PSRR \approx A_{EA} \cdot g_m \cdot R_{out}
\]

## Electrical use case

- Powering noise-sensitive analog blocks (ADCs, RF).
- Post-regulation after a switching converter.
- Battery-powered devices needing clean rails.

## Drawbacks

1. **Efficiency**: \(P_{loss} = (V_{in}-V_{out})I_{load}\); worse than switching regulators.
2. **Stability**: output capacitor ESR and load current affect phase margin; needs careful compensation.
3. **Dropout**: cannot regulate if \(V_{in}\) too close to \(V_{out}\).
4. **Thermal**: high current × dropout = heat.

---

*References: Analog Devices precision labs; TI LDO application notes.*

## Figures

**Figure:** Low-Dropout (LDO) Regulator: Clean Power from a Noisy Supply block diagram

**What it shows:** Typical schematic of Low-Dropout (LDO) Regulator: Clean Power from a Noisy Supply: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
