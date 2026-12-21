# Single-Stage Amplifiers: CS, CG, and Source Follower

*Analog IC Design - Basic to Medium*

---

## Common-Source (CS) amplifier

The most common single-stage amplifier. Input at gate, output at drain.

```
        VDD
         |
        RD (or current source load)
         |
   out--+-- drain
         |
        M1
         |
        GND (source)
   in -- gate
```

### Key equations

Voltage gain (with resistive load):

\[
A_v = -g_m R_D
\]

With active (current-source) load:

\[
A_v = -g_m (r_{o1} \parallel r_{o,load})
\]

Input resistance: very high (gate). Output resistance: \(R_D\) or \(r_o\).

### Electrical use case

- General-purpose voltage amplification.
- First stage of multi-stage amplifiers.

### Drawbacks

1. **Inverting** (180° phase).
2. **Miller effect**: \(C_{gd}\) multiplies by \((1+A_v)\), limiting bandwidth.
3. **Poor high-frequency** performance without cascoding.

## Common-Gate (CG) amplifier

Input at source, output at drain, gate biased.

### Key equations

Voltage gain:

\[
A_v \approx g_m R_D
\]

Input resistance:

\[
R_{in} \approx \frac{1}{g_m}
\]

### Electrical use case

- Low input impedance applications (e.g., transimpedance).
- RF front-ends (good high-frequency, no Miller).

### Drawbacks

1. Low input resistance (not ideal for voltage sensing).
2. Non-inverting but lower gain than CS for same power.

## Source Follower (Common-Drain)

Input at gate, output at source. Buffer stage.

### Key equations

Voltage gain:

\[
A_v \approx \frac{g_m}{g_m + g_{mb} + 1/R_S} \approx 1
\]

Output resistance:

\[
R_{out} \approx \frac{1}{g_m + g_{mb}}
\]

### Electrical use case

- Buffer / level shifter.
- Driving capacitive loads.
- Output stage of op-amps.

### Drawbacks

1. Gain < 1 (slightly).
2. Body effect (\(g_{mb}\)) reduces gain.
3. Cannot amplify voltage.

---

*References: Carusone/Johns & Martin; Berkeley EE140 notes.*

## Figures

**Figure:** Single-Stage Amplifiers: CS, CG, and Source Follower block diagram

**What it shows:** Typical schematic of Single-Stage Amplifiers: CS, CG, and Source Follower: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
