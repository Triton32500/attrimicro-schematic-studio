# Two-Stage Miller Op-Amp: From Differential Input to Output

*Analog IC Design - Medium*

---

## Architecture

A two-stage op-amp combines a differential input stage (with active load) and a common-source output stage, with **Miller compensation** for stability.

```
  Stage 1: differential pair + current-mirror load  ->  gain A1
  Stage 2: common-source (output)                   ->  gain A2
  Compensation: capacitor Cc between stages (Miller)
```

Total open-loop gain:

\[
A_{OL} = A_1 \cdot A_2 \approx (g_{m1} r_{o}) \cdot (g_{m2} r_{o2})
\]

## Miller compensation

A capacitor \(C_c\) between output and the high-impedance node of stage 1 creates a dominant pole and improves phase margin.

### Key equations (AICDesign / TI)

Gain-bandwidth product:

\[
GB \approx \frac{g_{m1}}{C_c}
\]

Slew rate:

\[
SR \approx \frac{I_5}{C_c}
\]

where \(I_5\) is the tail current of the input stage.

First-cut for ~60° phase margin:

\[
C_c \gtrsim 0.22\, C_L
\]

Output stage transconductance:

\[
g_{m2} \approx 2.2\, g_{m1}\frac{C_L}{C_c}
\]

## Stability check

Phase margin:

\[
PM = 180° + \angle T(j2\pi f_c)
\]

where \(T(s)=A_{OL}(s)\beta(s)\) is the loop gain and \(f_c\) is the unity-gain frequency. Target \(PM \ge 45°\) (TI recommends \(\ge 45°\)).

Rate of closure should be ~20 dB/decade; 40 dB/decade signals instability risk.

## Electrical use case

- General-purpose CMOS op-amps.
- ADC/DAC drivers, filters, sensor interfaces.

## Drawbacks

1. **Power**: two stages consume more current.
2. **Slew rate trade-off**: larger \(C_c\) improves stability but reduces SR.
3. **Output swing**: output stage headroom limits swing.
4. **Compensation is approximate**: always verify with simulation (loop gain, phase margin, transient response).

---

*References: AICDesign two-stage op-amp notes; TI Precision Labs stability; Silveira gm/ID paper.*

## Figures

**Figure:** Two-Stage Miller Op-Amp: From Differential Input to Output block diagram

**What it shows:** Typical schematic of Two-Stage Miller Op-Amp: From Differential Input to Output: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
