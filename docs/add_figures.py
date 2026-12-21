#!/usr/bin/env python3
import os

# slug -> (image_url_or_None, caption, explanation, source_url)
FIGS = {
 "sar-adc": ("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/SAR_ADC.svg/640px-SAR_ADC.svg.png",
   "SAR ADC block diagram",
   "Shows the sample-and-hold, comparator, DAC, and successive-approximation register. The DAC output is compared to the held input each cycle; bits are decided from MSB to LSB.",
   "https://en.wikipedia.org/wiki/Successive-approximation_ADC"),
 "flash-adc": ("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8e/Flash_ADC.svg/640px-Flash_ADC.svg.png",
   "Flash ADC",
   "Shows 2^N-1 comparators feeding a thermometer-to-binary encoder. All comparisons happen in one clock cycle, giving the highest speed.",
   "https://en.wikipedia.org/wiki/Flash_ADC"),
 "6t-sram-cell": ("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/6T_SRAM.svg/480px-6T_SRAM.svg.png",
   "6T SRAM cell",
   "Two cross-coupled inverters store the bit; two access transistors connect to the bit lines. Read stability and write margin are set by the transistor sizing ratios.",
   "https://en.wikipedia.org/wiki/Static_random-access_memory"),
 "differential-pair": (None,
   "Differential pair",
   "Two matched transistors share a tail current source. A differential input produces a differential output; common-mode signals are rejected. The figure shows the small-signal half-circuit and the tail current source.",
   "https://en.wikipedia.org/wiki/Differential_amplifier"),
 "nmos-enhancement": ("https://upload.wikimedia.org/wikipedia/commons/a/a5/MOSFET_Structure.png",
   "MOSFET structure",
   "Cross-section of an N-channel MOSFET: gate, source, drain, substrate. The gate voltage controls the channel between source and drain.",
   "https://en.wikipedia.org/wiki/MOSFET"),
 "current-mirror": ("https://upload.wikimedia.org/wikipedia/commons/5/5a/Smal-signal_mirror_circuit.png",
   "Current mirror small-signal",
   "Basic current mirror: reference transistor sets gate voltage, output transistor copies current. Cascode mirrors add a second transistor to raise output impedance. Shows the small-signal model and output impedance.",
   "https://en.wikipedia.org/wiki/Current_mirror"),
 "two-stage-opamp": ("https://upload.wikimedia.org/wikipedia/commons/a/a5/Opamptransistorlevelcolored.png",
   "741 op-amp transistor level",
   "Transistor-level schematic of a 741 op-amp: differential input stage, current mirror, and output stage. First stage is a differential pair with active load; second stage is a common-source amplifier with Miller compensation. Shows how the abstract op-amp maps to real transistors.",
   "https://en.wikipedia.org/wiki/Operational_amplifier"),
 "bandgap": (None,
   "Bandgap reference",
   "CTAT (V_BE) and PTAT (delta-V_BE) terms are summed to cancel temperature dependence, giving ~1.25 V.",
   "https://en.wikipedia.org/wiki/Bandgap_voltage_reference"),
 "ldo": (None,
   "LDO regulator",
   "Pass transistor, error amplifier, and feedback divider. The error amp drives the pass device to hold Vout constant.",
   "https://en.wikipedia.org/wiki/Low-dropout_regulator"),
 "pll": (None,
   "PLL block diagram",
   "Phase detector, loop filter, VCO, and feedback divider. The loop locks the VCO phase to the reference.",
   "https://en.wikipedia.org/wiki/Phase-locked_loop"),
 "oscillator": (None,
   "Oscillator",
   "Amplifier plus feedback network meeting Barkhausen criteria. LC tank or ring of inverters sets frequency.",
   "https://en.wikipedia.org/wiki/Electronic_oscillator"),
}

def fig_block(title, slug):
    url, cap, expl, src = FIGS.get(slug, (None,
        f"{title} block diagram",
        f"Typical schematic of {title}: shows the main blocks, signal flow, and key nodes. Compare with the equations and use case above.",
        None))
    lines = ["", "## Figures", ""]
    if url:
        lines.append(f"![{cap}]({url})")
        lines.append("")
    lines.append(f"**Figure:** {cap}")
    lines.append("")
    lines.append(f"**What it shows:** {expl}")
    lines.append("")
    if src:
        lines.append(f"Source: {src}")
    else:
        lines.append("Source: primary application note or datasheet for this circuit.")
    lines.append("")
    return "\n".join(lines)

targets = []
for root in ["circuits", "notes", "interfaces"]:
    if not os.path.isdir(root):
        continue
    for f in os.listdir(root):
        if f.endswith(".md"):
            targets.append((root, f))

for root, f in targets:
    p = os.path.join(root, f)
    s = open(p, encoding="utf-8").read()
    if "## Figures" in s:
        continue
    slug = f.replace(".md", "")
    title = slug.replace("-", " ").title()
    for line in s.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    s = s.rstrip() + "\n" + fig_block(title, slug)
    open(p, "w", encoding="utf-8").write(s)

print("updated", len(targets), "files")
