# Sample and Hold (S/H): Freezing an Analog Voltage

*Electronic Circuits Study - Data Conversion*

## Overview
A sample-and-hold circuit captures an analog voltage at a specific instant and holds it steady for conversion or processing.

## Key Equations
```
V_hold = V_in (at sampling instant)
Droop rate = I_leak / C_hold
Acquisition time = (C_hold * V_step) / I_charge
Aperture jitter -> SNR degradation
```

## Electrical Use Case
ADC front-end; peak detection; data acquisition; switched-capacitor circuits.

## Drawbacks
Droop; charge injection; aperture jitter; hold-mode feedthrough; settling time.

## References
S/H circuit design; ADC front-end guides.
"""