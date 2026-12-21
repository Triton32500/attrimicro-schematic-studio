# SAR ADC

*Electronic Circuits Study â€" ADC*

---

## Overview

SAR ADC is a fundamental building block in adc design. This note covers its operating principle, key equations, electrical use cases, and drawbacks.

## Key Equations

$$
N cycles;  V_{LSB} = V_{REF}/2^N;  SNR = 6.02N+1.76 dB
$$

## Electrical Use Case

Medium speed/power; sensors, IoT.

## Drawbacks

Speed limited by N; DAC matching.

## References

SAR ADC

---
*Generated study note.*

## Figures

![SAR ADC block diagram](https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/SAR_ADC.svg/640px-SAR_ADC.svg.png)

**Figure:** SAR ADC block diagram

**What it shows:** Shows the sample-and-hold, comparator, DAC, and successive-approximation register. The DAC output is compared to the held input each cycle; bits are decided from MSB to LSB.

Source: https://en.wikipedia.org/wiki/Successive-approximation_ADC
