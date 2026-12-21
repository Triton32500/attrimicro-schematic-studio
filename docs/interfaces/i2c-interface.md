# I2C Interface

*Electronic Circuits Study - Interface*

## Overview

I2C Interface is a key building block in interface design. This note covers its operating principle, key parameters, use cases, and drawbacks.

## Key Parameters / Equations

```
SDA/SCL open-drain; 7/10-bit addr; ACK/NACK; clock stretching; speed 100k/400k/1M/3.4M
```

## Electrical Use Case

Multi-device bus; low pin count; simple wiring.

## Drawbacks

Slow; pull-ups; bus capacitance limits speed; no flow control.

## References

I2C spec (NXP)

---
*Generated study note.*

## Figures

**Figure:** I2C Interface block diagram

**What it shows:** Typical schematic of I2C Interface: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.

Source: primary application note or datasheet for this circuit.
