# Current Mirrors: Copying a Bias Current with Precision

*Analog IC Design - Basic to Medium*

---

## Why we need current mirrors

In analog IC design, a stable reference current (e.g., from a bandgap or a resistor) must be copied to many locations: biasing amplifiers, loads, and current sources. A **current mirror** does this by exploiting the fact that two matched transistors with the same gate-source (or base-emitter) voltage carry the same drain (or collector) current.

## The simple MOS current mirror

```
        VDD
         |
    M_ref  M_out
      |      |
      +--+---+
         |
        Vbias (gate)
```

Reference transistor M_ref is diode-connected (gate tied to drain). Its gate voltage sets the current in M_out.

### Key equations

For matched devices in saturation:

\[
I_D = \frac{1}{2}\mu C_{ox}\frac{W}{L}(V_{GS}-V_{TH})^2(1+\lambda V_{DS})
\]

If \(V_{GS}\) is shared and \(\lambda V_{DS}\) is small:

\[
\frac{I_{out}}{I_{ref}} \approx \frac{(W/L)_{out}}{(W/L)_{ref}}
\]

Output resistance:

\[
R_{out} \approx \frac{1}{\lambda I_D} = r_o
\]

### Electrical use case

- Biasing a differential pair tail current.
- Providing active loads for amplifiers.
- Generating multiple scaled bias currents from one reference.

### Drawbacks

1. **Channel-length modulation**: if \(V_{DS,out} \neq V_{DS,ref}\), the ratio drifts. Error \(\approx \lambda \Delta V_{DS}\).
2. **Low output resistance** (\(r_o\)): limits gain when used as a load.
3. **Headroom**: M_ref needs \(V_{DS} \ge V_{OV}\) (overdrive). Minimum output voltage \(\approx V_{OV}\).
4. **Matching**: threshold voltage and \(W/L\) mismatch cause gain error.

## Cascode current mirror (medium)

Stacking a cascode device raises output resistance to roughly \(g_m r_o^2\):

\[
R_{out} \approx g_m r_o^2
\]

at the cost of headroom: minimum output voltage \(\approx 2V_{OV}\).

### Trade-off summary

| Property | Simple mirror | Cascode mirror |
|---|---|---|
| Output resistance | \(r_o\) | \(g_m r_o^2\) |
| Min output voltage | \(V_{OV}\) | \(2V_{OV}\) |
| Accuracy | Moderate | High |
| Headroom | Good | Reduced |

## Practical tips

- Match \(V_{DS}\) between reference and output to minimize \(\lambda\) error.
- Use larger L to reduce \(\lambda\) and improve matching.
- For high accuracy, use cascode mirrors; for low voltage, use simple or wide-swing mirrors.

---

*References: Carusone/Johns & Martin; AICDesign lecture notes; CMOSedu study guide.*

## Figures

**Figure:** Current Mirrors: Copying a Bias Current with Precision block diagram

**What it shows:** Typical schematic of Current Mirrors: Copying a Bias Current with Precision: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
