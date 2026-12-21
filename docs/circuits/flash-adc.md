# Flash ADC

*Electronic Circuits Study â€" ADC*

---

## Overview

Flash ADC is a fundamental building block in adc design. This note covers its operating principle, key equations, electrical use cases, and drawbacks.

## Key Equations

```
2^N - 1 comparators;  T_conv = 1 cycle;  resolution N
```

## Electrical Use Case

Highest speed; radar, UWB, scopes.

## Drawbacks

Area/power grows 2^N; limited to ~8 bits.

## References

Flash ADC

---
*Generated study note.*

## Figures

![Flash ADC](https://upload.wikimedia.org/wikipedia/commons/thumb/8/8e/Flash_ADC.svg/640px-Flash_ADC.svg.png)

**Figure:** Flash ADC

**What it shows:** Shows 2^N-1 comparators feeding a thermometer-to-binary encoder. All comparisons happen in one clock cycle, giving the highest speed.

Source: https://en.wikipedia.org/wiki/Flash_ADC
