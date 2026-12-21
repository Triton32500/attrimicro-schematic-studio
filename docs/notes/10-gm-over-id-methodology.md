# The \(g_m/I_D\) Methodology: Sizing Transistors by Efficiency

*Analog IC Design - Medium*

---

## Why gm/ID

Traditional square-law sizing (\(I_D \propto (V_{GS}-V_{TH})^2\)) only works in strong inversion. The \(g_m/I_D\) method works across weak, moderate, and strong inversion, and ties sizing directly to specifications.

## Definition

\[
\frac{g_m}{I_D} = \frac{\partial \ln I_D}{\partial V_{GS}}
\]

This is the transconductance efficiency: how much \(g_m\) you get per unit current. Higher \(g_m/I_D\) = more efficient (weak inversion); lower = less efficient (strong inversion).

## Sizing procedure (Silveira et al.)

1. Determine required \(g_m\) from spec (e.g., bandwidth \(f_T \approx g_m/(2\pi C_L)\)).
2. Choose \(g_m/I_D\) to trade power, speed, area, headroom.
3. Compute \(I_D = g_m / (g_m/I_D)\).
4. Use process device data (lookup table) to find \(W/L\) for that \(g_m/I_D\) and \(I_D\).

## Key relationships

In strong inversion (long-channel):

\[
\frac{g_m}{I_D} \approx \frac{2}{V_{OV}}
\]

\[
I_D \approx \frac{1}{2}\mu C_{ox}\frac{W}{L}V_{OV}^2
\]

In weak inversion:

\[
\frac{g_m}{I_D} \approx \frac{1}{n V_T} \approx 25\text{-}30\ \text{V}^{-1}
\]

## Electrical use case

- Low-power analog design.
- Op-amp input stage sizing.
- Any design needing explicit power/bandwidth trade-off.

## Drawbacks

1. **Needs device data**: \(g_m/I_D\) vs. normalized current is process-specific; requires simulation or measurement.
2. **Parasitics**: high \(g_m/I_D\) (large devices) increases parasitic capacitance, limiting speed.
3. **Headroom**: weak inversion needs larger devices and more voltage headroom.

---

*References: Silveira, Flandre, Jespers, IEEE JSSC 1996; TI Precision Labs.*

## Figures

**Figure:** The \(g_m/I_D\) Methodology: Sizing Transistors by Efficiency block diagram

**What it shows:** Typical schematic of The \(g_m/I_D\) Methodology: Sizing Transistors by Efficiency: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
