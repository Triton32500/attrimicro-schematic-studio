# Bandgap Voltage Reference: Temperature-Independent Bias

*Analog IC Design - Medium*

---

## The problem

A simple resistor + diode reference has a negative temperature coefficient (TC): \(V_{BE}\) drops ~2 mV/°C. We need a voltage that stays constant across temperature.

## The idea

Combine a **CTAT** (complementary to absolute temperature) term with a **PTAT** (proportional to absolute temperature) term:

\[
V_{REF} = V_{CTAT} + K \cdot V_{PTAT}
\]

\(V_{BE}\) is CTAT; \(\Delta V_{BE}\) between two junctions at different current densities is PTAT.

### Key equations

Thermal voltage:

\[
V_T = \frac{kT}{q}
\]

PTAT voltage difference:

\[
\Delta V_{BE} = V_T \ln N
\]

where \(N\) is the current-density ratio between two diodes.

PTAT current:

\[
I_{PTAT} = \frac{\Delta V_{BE}}{R} = \frac{V_T \ln N}{R}
\]

Reference voltage:

\[
V_{REF} \approx V_{BE} + K\,\Delta V_{BE}
\]

Choose \(K\) so the first-order temperature terms cancel:

\[
\frac{dV_{REF}}{dT} = \frac{dV_{BE}}{dT} + K\frac{d(\Delta V_{BE})}{dT} \approx 0
\]

Result: \(V_{REF} \approx 1.25\,\text{V}\) (the silicon bandgap voltage), nearly temperature-independent.

## Electrical use case

- Reference for ADCs, DACs, and LDOs.
- Bias current generation.
- Precision measurement systems.

## Drawbacks

1. **Curvature**: higher-order terms remain; not perfectly flat over wide temp range.
2. **Startup**: needs a startup circuit to avoid the zero-current state.
3. **Noise**: resistor and transistor noise contribute.
4. **Area**: needs matched devices and resistor; trimming often required.

---

*References: AICDesign temperature-stable references; CMOSedu study guide.*

## Figures

**Figure:** Bandgap Voltage Reference: Temperature-Independent Bias block diagram

**What it shows:** Typical schematic of Bandgap Voltage Reference: Temperature-Independent Bias: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
