#!/usr/bin/env python3
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "interfaces")
os.makedirs(OUT, exist_ok=True)

TOPICS = [
("i2c-interface","I2C Interface","Interface",
 "SDA/SCL open-drain; 7/10-bit addr; ACK/NACK; clock stretching; speed 100k/400k/1M/3.4M",
 "Multi-device bus; low pin count; simple wiring.",
 "Slow; pull-ups; bus capacitance limits speed; no flow control.",
 "I2C spec (NXP)"),
("spi-interface","SPI Interface","Interface",
 "MOSI/MISO/SCK/CS; full duplex; master/slave; clock polarity/phase (CPOL/CPHA)",
 "High speed; simple; flexible word size.",
 "More pins; no addressing; no ACK; master only.",
 "SPI spec"),
("uart-interface","UART Interface","Interface",
 "TX/RX; start/stop bits; baud rate; parity; 8N1 typical",
 "Simple; asynchronous; point-to-point.",
 "No clock; baud mismatch; limited distance.",
 "UART standards"),
("can-bus","CAN Bus","Interface",
 "Differential; arbitration by ID; CRC; ACK; error frames; up to 1 Mbps (CAN-FD higher)",
 "Robust; automotive; multi-master; error handling.",
 "Complexity; cost; limited bandwidth.",
 "CAN spec (Bosch)"),
("usb-interface","USB Interface","Interface",
 "D+/D- differential; NRZI; packets; endpoints; host/device; 1.5/12/480/5/10/20 Gbps",
 "Universal; hot-plug; power delivery.",
 "Complexity; host required; licensing.",
 "USB spec"),
("memory-architecture","Memory Architecture","Memory",
 "Banks, rows, columns; address decoding; sense amps; row/column mux",
 "Organizes large memory; parallel access; scalability.",
 "Complexity; latency; power.",
 "Memory architecture texts"),
("memory-page","Memory Page Management","Memory",
 "Page = block of memory; page table; TLB; page fault; virtual to physical",
 "Virtual memory; isolation; large address space.",
 "Page table overhead; TLB misses; complexity.",
 "OS memory management"),
("memory-controller","Memory Controller","Memory",
 "Scheduling; refresh; bank management; timing (tRCD, tRP, tCAS); QoS",
 "Maximizes bandwidth; handles refresh; QoS.",
 "Complexity; power; latency.",
 "DDR controller specs"),
("dma-engine","DMA Engine","Engine",
 "Direct memory access; channels; burst; scatter-gather; no CPU involvement",
 "Offloads CPU; high throughput; low latency.",
 "Coherency; bus contention; complexity.",
 "DMA design"),
("cache-memory","Cache Memory (L1/L2/L3)","Memory",
 "Associativity; LRU; write-back/write-through; hit/miss; coherence (MESI)",
 "Speeds CPU; reduces memory traffic.",
 "Coherency; area; power; complexity.",
 "Cache design"),
("memory-bus","Memory Bus (AHB/APB/AXI)","Interface",
 "AHB: high performance; APB: low power peripheral; AXI: high bandwidth, multiple channels",
 "Standardized; scalable; IP reuse.",
 "Complexity; verification; area.",
 "AMBA spec"),
("clock-engine","Clock Engine","Engine",
 "PLL/DLL; clock gating; clock tree; skew; jitter; distribution",
 "Timing; power saving; synchronization.",
 "Skew; jitter; power; complexity.",
 "Clock design"),
("power-engine","Power Management Engine","Engine",
 "DVFS; power gating; voltage islands; sleep modes; PMIC",
 "Power savings; thermal management.",
 "Complexity; wake-up latency; state retention.",
 "Power management"),
("reset-engine","Reset Engine","Engine",
 "POR; brown-out; watchdog; reset distribution; de-assertion",
 "Reliable startup; recovery.",
 "Reset glitches; timing; distribution.",
 "Reset design"),
("interrupt-controller","Interrupt Controller","Engine",
 "IRQ lines; priority; vector table; masking; nesting",
 "Responsive; low latency; flexible.",
 "Priority inversion; latency; complexity.",
 "Interrupt controller (NVIC)"),
("timer-counter","Timer / Counter","Engine",
 "Prescaler; compare; capture; PWM; overflow",
 "Timing; event counting; PWM generation.",
 "Resolution; overflow; accuracy.",
 "Timer design"),
("pwm-engine","PWM Engine","Engine",
 "Duty cycle; frequency; resolution; dead-time",
 "Motor control; LED dimming; power conversion.",
 "EMI; resolution trade-off; switching loss.",
 "PWM design"),
("gpio-engine","GPIO Engine","Engine",
 "Pin mux; drive strength; pull-up/down; interrupt; debounce",
 "Flexible I/O; low cost.",
 "Limited speed; ESD; pin count.",
 "GPIO design"),
("sensor-interface","Sensor Interface","Interface",
 "Analog front-end; ADC; digital filter; I2C/SPI; calibration",
 "Connects sensors to digital world.",
 "Noise; calibration; power; accuracy.",
 "Sensor interface design"),
("motor-driver","Motor Driver","Engine",
 "H-bridge; PWM; current sensing; protection; FET drivers",
 "Drives motors; speed/torque control.",
 "Heat; EMI; protection; efficiency.",
 "Motor driver ICs"),
]

for slug, title, cat, math, use, draw, refs in TOPICS:
    content = f"""# {title}

*Electronic Circuits Study — {cat}*

## Overview

{title} is a key building block in {cat.lower()} design. This note covers its operating principle, key parameters, use cases, and drawbacks.

## Key Parameters / Equations

```
{math}
```

## Electrical Use Case

{use}

## Drawbacks

{draw}

## References

{refs}

---
*Generated study note.*
"""
    path = os.path.join(OUT, f"{slug}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# Index append handled separately
print("Generated", len(TOPICS), "notes in", OUT)
"""
if __name__ == "__main__":
    pass
"""
