# SAR ADC: Successive Approximation in Silicon

*Analog IC Design - Medium*

---

## What it does

A Successive Approximation Register (SAR) ADC converts an analog voltage to an N-bit digital code using a binary search. It is the most common architecture for medium-speed, medium-resolution converters.

## Architecture

```
  Vin --[S/H]--> comparator --+
                              |
  DAC (binary-weighted) <---- SAR logic
                              |
                          digital code (N bits)
```

## Conversion process

For N bits, N comparison cycles:

1. Set MSB to 1, others 0; compare \(V_{DAC}\) vs \(V_{in}\).
2. If \(V_{DAC} < V_{in}\), keep bit 1; else clear it.
3. Proceed to next bit.

Total conversion time: \(N \cdot T_{cycle}\).

## Key equations

Resolution (LSB size):

\[
V_{LSB} = \frac{V_{REF}}{2^N}
\]

Conversion time:

\[
T_{conv} = N \cdot T_{cycle}
\]

Sampling rate:

\[
f_s = \frac{1}{T_{conv} + T_{acq}}
\]

Energy per conversion (approximate, charge-redistribution):

\[
E \approx C_{DAC} \cdot V_{REF}^2 \cdot (2^{N-1} + \dots)
\]

SNR (ideal, quantization noise):

\[
SNR = 6.02N + 1.76 \text{ dB}
\]

## Electrical use case

- Sensor interfaces, battery monitoring.
- Medium-speed data acquisition (1 kS/s to few MS/s).
- IoT and wearable devices (low power).

## Drawbacks

1. **Speed**: N cycles per conversion; slower than flash.
2. **Comparator accuracy**: must resolve to 1 LSB; offset and noise matter.
3. **DAC matching**: capacitor/DAC mismatch limits linearity (INL/DNL).
4. **Power**: comparator and DAC switching; higher N costs more energy.

---

*References: Analog Devices data converter tutorials; TI SAR ADC guides.*

## Figures

**Figure:** SAR ADC: Successive Approximation in Silicon block diagram

**What it shows:** Typical schematic of SAR ADC: Successive Approximation in Silicon: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
