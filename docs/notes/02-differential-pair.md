# The Differential Pair: The Heart of Analog Amplifiers

*Analog IC Design - Basic to Medium*

---

## What it does

A differential pair takes two input voltages \(v_1, v_2\) and produces an output proportional to their **difference** \(v_{id}=v_1-v_2\), while rejecting their **common-mode** \(v_{ic}=(v_1+v_2)/2\). This common-mode rejection is what makes analog circuits robust to noise and supply variations.

## Basic MOS differential pair

```
        VDD
         |
    M1    M2
     |    |
   v1|    |v2
     +----+
        |
       ISS (tail current source)
        |
       GND
```

At zero differential input, the tail current \(I_{SS}\) splits equally: \(I_{D1}=I_{D2}=I_{SS}/2\).

### Key equations

Differential input voltage:

\[
v_{id} = v_1 - v_2
\]

Common-mode input:

\[
v_{ic} = \frac{v_1 + v_2}{2}
\]

For small signals, transconductance:

\[
g_m = \sqrt{2\mu C_{ox}(W/L)I_D}
\]

Voltage gain with current-mirror load:

\[
A_v \approx g_m \cdot R_{out}
\]

where \(R_{out}\) is the output resistance of the load (mirror).

Slew rate (limited by tail current charging \(C_L\)):

\[
SR = \frac{I_{SS}}{C_L}
\]

### Input common-mode range (ICMR)

The pair stays in saturation when:

\[
V_{GS} + V_{OV,tail} \le v_{ic} \le V_{DD} - V_{OV,load} - |V_{OV,input}|
\]

### Electrical use case

- Input stage of op-amps and comparators.
- Sense amplifiers in data converters.
- Any circuit needing common-mode rejection.

### Drawbacks

1. **Limited linear range**: the pair is linear only for \(|v_{id}| \ll V_{OV}\) (roughly \(|v_{id}| < 2V_{OV}/\sqrt{2}\)).
2. **Tail current source**: must have high output resistance; otherwise common-mode gain rises.
3. **Slew rate limit**: large signals charge \(C_L\) at rate \(I_{SS}/C_L\); too slow causes slewing.
4. **Noise**: input-referred noise depends on \(g_m\) of input devices; trade-off with power.

## Medium: with current-mirror load

Replacing the resistive load with a current mirror converts the differential current into a single-ended output with gain:

\[
A_v \approx g_{m,input} \cdot (r_{o,input} \parallel r_{o,load})
\]

This is the basis of most CMOS op-amp input stages.

---

*References: AICDesign differential amplifier notes; CMOSedu study guide.*

## Figures

**Figure:** The Differential Pair: The Heart of Analog Amplifiers block diagram

**What it shows:** Typical schematic of The Differential Pair: The Heart of Analog Amplifiers: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
