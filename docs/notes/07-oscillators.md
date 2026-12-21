# Oscillators: Generating a Clock from Noise

*Analog IC Design - Medium*

---

## Barkhausen criterion

An oscillator sustains oscillation when:

\[
|A\beta| = 1 \quad \text{and} \quad \angle(A\beta) = 0° \text{ (or 360°)}
\]

at the oscillation frequency.

## Ring oscillator

An odd number of inverting stages in a loop. Simple, wide tuning range, no inductor.

### Key equations

Oscillation frequency (N stages, delay \(\tau_d\) per stage):

\[
f_{osc} \approx \frac{1}{2 N \tau_d}
\]

Phase noise (Leeson-like, simplified):

\[
\mathcal{L}(\Delta f) \propto \frac{1}{\Delta f^2} \cdot \frac{kT}{P} \cdot \frac{f_{osc}^2}{Q^2}
\]

Ring oscillators have low Q, so phase noise is worse than LC.

## LC oscillator

Resonant tank (inductor + capacitor) with an amplifier to sustain losses.

### Key equations

Resonant frequency:

\[
f_{osc} = \frac{1}{2\pi\sqrt{LC}}
\]

Quality factor:

\[
Q = \frac{\omega_0 L}{R} = \omega_0 C R
\]

Phase noise (Leeson):

\[
\mathcal{L}(\Delta f) = 10\log\left(\frac{F k T}{2 P_{sig}}\left(1+\frac{f_0^2}{Q^2 \Delta f^2}\right)\left(1+\frac{\Delta f_{1/f^3}}{|\Delta f|}\right)\right)
\]

## Electrical use case

- Clock generation (CPU, SoC).
- RF local oscillators (LC for low phase noise).
- Sensor interfaces (ring for low area/power).

## Drawbacks

1. **Phase noise**: ring oscillators noisy; LC needs large inductor area.
2. **Power vs. noise trade-off**.
3. **Frequency accuracy**: process/voltage/temperature variation; needs calibration or PLL.
4. **Startup**: must ensure oscillation begins.

---

*References: Razavi RF Microelectronics; TI oscillators.*

## Figures

**Figure:** Oscillators: Generating a Clock from Noise block diagram

**What it shows:** Typical schematic of Oscillators: Generating a Clock from Noise: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
