# 6T SRAM Cell

*Electronic Circuits Study â€" Memory*

---

## Overview

6T SRAM Cell is a fundamental building block in memory design. This note covers its operating principle, key equations, electrical use cases, and drawbacks.

## Key Equations

$$
V_{trip} = (W/L)_pd/(W/L)_pu * (V_{DD} - V_{th});  SNM = min(V_{trip}_left, V_{trip}_right)
$$

## Electrical Use Case

Cache, registers; fast, no refresh, stable.

## Drawbacks

Large area; static power; read/write disturb.

## References

SRAM design guides

---
*Generated study note.*

## Figures

![6T SRAM cell](https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/6T_SRAM.svg/480px-6T_SRAM.svg.png)

**Figure:** 6T SRAM cell

**What it shows:** Two cross-coupled inverters store the bit; two access transistors connect to the bit lines. Read stability and write margin are set by the transistor sizing ratios.

Source: https://en.wikipedia.org/wiki/Static_random-access_memory
