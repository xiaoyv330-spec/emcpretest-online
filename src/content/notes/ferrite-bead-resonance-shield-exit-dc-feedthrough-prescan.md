---
title: "Ferrite Bead Self-Resonance on Shielded Power Feedthroughs"
seoTitle: "Ferrite Bead Resonance on Shielded Power Feedthroughs"
description: "Why DC bias current collapses 600-ohm 0603 ferrite beads by 78% and how parasitic capacitance bypasses EMI shield walls above 350 MHz."
pubDate: 2027-03-17T16:38:14Z
updatedDate: 2027-03-17T16:38:14Z
authorId: "conducted-emc-desk"
category: "Conducted EMC"
standardRef: "FCC 47 CFR 15.107"
takeaway: "A standard 0603 ferrite bead rated for 600 ohms at 100 MHz loses 78% of its blocking impedance under 450 mA DC bias, dropping to 132 ohms before turning capacitive past 350 MHz. When routed beneath an EMI shield perimeter without an adjacent shunt capacitor, high-frequency switch-node spurs ride right through the saturated bead. Always verify impedance under full load current and pair low-bias beads with X2Y or 10 nF feedthrough shunts."
chartImage: "/charts/ferrite-bead-resonance-shield-exit-dc-feedthrough-prescan.webp"
ogImage: "/charts/ferrite-bead-resonance-shield-exit-dc-feedthrough-prescan-og.jpg"
chartAlt: "Log-frequency curve of 0603 600-ohm ferrite bead impedance at 0 mA versus 450 mA DC bias showing capacitive roll-off above 350 MHz"
figcaption: "Measured impedance magnitude |Z| across 10 MHz to 2.4 GHz comparing zero-bias datasheet rating against 450 mA saturated DC core collapse and compensated Pi feedthrough."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "lisn-impedance-stabilization-conducted-emissions-150khz-30mhz"
faqs:
  - q: "Why does a ferrite bead make a shielded 240 MHz clock spur worse under load?"
    a: "At elevated DC load current, core permeability saturates, shifting the self-resonant peak downward and leaving a high-Q LC tank between bead inductance and downstream bypass capacitors that peaks near VHF clock harmonics."
  - q: "Should the shield wall land over the body of the ferrite bead or behind it?"
    a: "Place the ferrite bead directly inside the perimeter gap or immediately behind a Layer-2 stripline entry tunnel, flanked by short ground stitching vias and a shunt ceramic capacitor inside the quiet zone."
  - q: "How do I test whether DC bias saturation is causing a radiated harness failure?"
    a: "Sweep the exit trace with a 5 mm magnetic near-field loop at zero load versus full rated load, or substitute a bench wire-wound choke temporarily to observe whether the 80-250 MHz noise floor drops."
  - q: "Are 120-ohm high-current beads better than 600-ohm signal beads on PMIC rails?"
    a: "Yes for currents exceeding 300 mA. Lower-impedance power beads use coarser winding geometry and higher saturation flux limits, preserving higher resistive loss R above 100 MHz under real operating current."
citations:
  - code: "FCC 47 CFR 15.107"
    title: "FCC Title 47 Part 15 — Conducted and Radiated Emission Limits"
    publisher: "eCFR"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "AN-139"
    title: "Analog Devices AN-139 — Common-Mode and Power Entry Filtering Techniques"
    publisher: "Analog Devices"
    url: "https://www.analog.com/en/resources/app-notes/an-139.html"
  - code: "SZZA009"
    title: "Texas Instruments SZZA009 — High-Speed PCB Layout Techniques"
    publisher: "Texas Instruments"
    url: "https://www.ti.com/lit/an/szza009/szza009.pdf"
---

## Why Solid EMI Shields Still Leak Through Filtered DC Feedthroughs

Designing a continuous stamped EMI enclosure around an RF synthesizer or switching regulator only contains fields radiating directly through air. Any copper power trace exiting through an under-wall Layer-3 tunnel or through a perimeter castellation behaves as a direct conducted antenna if its high-frequency series impedance collapses. Most hardware schematics drop a single 0603 chip ferrite bead rated at "600 &Omega; @ 100 MHz" on the 3.3 V or 1.8 V exit rail, trusting the catalog headline number to block 100 to 900 MHz noise from reaching downstream board connectors.

Bench probing immediately exposes why that headline spec fails in real hardware. Catalog curves default to zero milliampere DC test current inside a VNA two-port fixture. The moment a baseband IC or low-noise amplifier draws 450 mA through that miniature multilayer nickel-zinc (NiZn) sintered ferrite body, static magnetic flux drives the core toward saturation. Effective permeability drops sharply, collapsing the 100 MHz resistive loss peak from `610 Ohm` down to `132 Ohm`—a 78% loss of blocking attenuation right inside automotive FM and VHF commercial limits governed by <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15" rel="noopener noreferrer">FCC 47 CFR Part 15</a>.

Above 350 MHz, inter-turn parasitic capacitance (`Cp ~ 1.2-2.5 pF`) shunts directly across the ferrite internal electrodes. Beyond its self-resonant frequency (SRF), a ferrite bead stops acting like an inductive resistor and becomes a tiny coupling capacitor, passing 500 MHz to 2.4 GHz oscillator harmonics straight out underneath the shield fence without resistance.

## Separating Inductive Peak, Resistive Damping, and Capacitive Bypass

Inspecting complex impedance `Z = R + jX` rather than scalar magnitude `|Z|` clarifies how ferrites behave at shield exits. Below roughly 30 MHz, ferrite beads exhibit predominantly reactive impedance (`X > R`). If you place a primarily inductive bead right between two low-ESR ceramic capacitors (`C1 = 1 uF` inside the shield, `C2 = 100 nF` outside), they form an under-damped parallel LC filter whose resonant gain peaks by +6 to +12 dB at:

`f_res = 1 / (2 * pi * sqrt(L_bead(I_dc) * C_eq))`

When `I_dc` saturates the ferrite, `L_bead` falls from roughly `1.2 uH` down to `0.25 uH`, shifting that resonant ringing peak directly upward into high-speed memory or converter harmonic bands. Above the crossover frequency where core eddy and hysteresis losses take over (`R > X`), the bead acts as a pure VHF resistor turning RF current into minute heat—provided saturation has not crushed its core losses.

Once frequency climbs above SRF, capacitive reactance `Xc = 1 / (2 * pi * f * Cp)` drops steadily below `100 Ohm`. At 1.0 GHz, a `1.8 pF` inter-turn stray capacitance exhibits just `Xc = 88 Ohm`. At 2.4 GHz Wi-Fi frequencies, `Xc = 37 Ohm`, rendering the single 0603 bead nearly transparent to RF exit leakage; compare conducted entry suppression setups inside our <a href="/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/">LISN conducted emissions guide</a> and <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">buck converter near-field diagnostic note</a>.

<div class="emc-data-wrap">
<table>
  <caption>0603 Ferrite Feedthrough Bench Response Under Zero vs. 450 mA DC Load (Shield Perimeter Tunnel Exit)</caption>
  <thead>
    <tr>
      <th scope="col">Feedthrough Topology</th>
      <th scope="col">DC Resistance</th>
      <th scope="col">|Z| @ 100 MHz (0 mA)</th>
      <th scope="col">|Z| @ 100 MHz (450 mA)</th>
      <th scope="col">RF Exit Attenuation @ 500 MHz</th>
      <th scope="col">LC Ringing Risk (&lt; 30 MHz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>600-&Omega; Signal Bead Alone</td>
      <td>0.38 &Omega;</td>
      <td>610 &Omega;</td>
      <td>132 &Omega;</td>
      <td>11.4 dB</td>
      <td>High (+8 dB gain peak)</td>
    </tr>
    <tr>
      <td>600-&Omega; Bead + 10 nF Shunt Inside</td>
      <td>0.38 &Omega;</td>
      <td>610 &Omega;</td>
      <td>132 &Omega;</td>
      <td>21.8 dB</td>
      <td>Moderate (damped &ge; 50 MHz)</td>
    </tr>
    <tr>
      <td>120-&Omega; 2A Power Bead + 10 nF Pi</td>
      <td>0.05 &Omega;</td>
      <td>128 &Omega;</td>
      <td>104 &Omega;</td>
      <td>28.6 dB</td>
      <td>Low (&lt; 1.5 dB Q factor)</td>
    </tr>
    <tr>
      <td>0603 Feedthrough 3-Terminal Cap (10 nF)</td>
      <td>0.02 &Omega;</td>
      <td>0.2 &Omega; shunt</td>
      <td>0.2 &Omega; shunt</td>
      <td>36.2 dB</td>
      <td>None (wideband GHz return)</td>
    </tr>
  </tbody>
</table>
</div>

## Worked Example: Calculating 500 mA Saturation & Pi-Filter Partitioning

Suppose a 1.8 V power rail feeding a transceiver IC draws `450 mA` continuous current (with 620 mA transmit bursts) through an internal stripline trace passing underneath a C7521 ground perimeter land. The goal is suppressing 240 MHz clock harmonics and 800 MHz synthesizer spurs by at least 25 dB at the shield boundary without incurring more than 35 mV IR voltage droop:

1. **DC Drop Check:** Using a standard 600-&Omega; 0603 signal bead (`R_dc = 0.38 Ohm`) at 620 mA causes `dV = 0.62 * 0.38 = 235 mV`—unacceptable 13% rail sag! Switching to a low-DCR 120-&Omega; 2A power bead (`R_dc = 0.05 Ohm`) drops loss to `dV = 31 mV`, preserving core bias headroom.
2. **Real Saturation Derating:** Keeping DC bias below 25% of the bead's rated maximum DC current prevents permeability collapse. A 2,000 mA bead running at 450 mA sits at 22.5% of rated limit, holding over 80% of its zero-bias impedance at 100 MHz (`104 Ohm` vs `128 Ohm`).
3. **Shunt Cap Voltage Divider Across Exit:** Pairing the `104 Ohm` bead with a tight 0402 10 nF X7R shunt capacitor (`ESL ~ 0.45 nH`, series resonant near 75 MHz) plus a parallel 100 pF C0G cap (series resonant near 550 MHz) forms a voltage divider right inside the shield boundary. At 240 MHz, the 10 nF capacitor reactance is roughly `X_L = 2 * pi * 240 MHz * 0.45 nH = 0.68 Ohm`, giving ideal voltage division:

`A_240MHz = 20 * log10((104 + 0.68) / 0.68) = 43.7 dB`

Real PCB mutual inductance across adjacent vias caps actual isolation at roughly 28-31 dB—more than double what the standalone saturated signal bead achieved. Aligning ground via placement with guidelines from <a href="https://www.ti.com/lit/an/szza009/szza009.pdf" rel="noopener noreferrer">TI high-speed layout notes</a> and <a href="https://www.analog.com/en/resources/app-notes/an-139.html" rel="noopener noreferrer">Analog Devices power filtering notes</a> stops return-plane bypass coupling around the bead body.

## Bench Near-Field Verification & Layout Remediation Rules

Never verify a shield-exit filter strictly on schematic value labels. Place a 5 mm magnetic H-loop probe directly parallel to the exiting DC trace 15 mm outside the shield skirt, first with a 0-&Omega; jumper replacing the bead, and then with full DC load engaged:

- **Move the exit filter flush under the shield border:** Do not leave 10 mm of unshielded copper trace inside the shield before hitting the ferrite bead; long internal feed traces act as loop antennas picking up cavity magnetic fields and bypassing the shield wall via common-mode return paths.
- **Avoid shared ground vias between input and output shunt caps:** Connect the internal noisy-side capacitor ground via directly to Layer-2 ground inside the cavity, and place a separate external ground via for the post-bead clean capacitor. Sharing one via injects noisy return voltage straight across the common via barrel inductance (`~0.4 nH`).
- **Check capacitive SRF pass-through above 500 MHz:** If near-field scans still show 700-1,800 MHz RF carrier spurs riding down a DC supply wire despite a good ferrite bead, insert an 0402 100 pF C0G shunt capacitor or a three-terminal feedthrough capacitor directly at the shield wall entry.
- **Maintain symmetric Layer-2 copper plane coverage:** Never allow the power tunnel to cross an isolated plane split beneath the perimeter shield solder land; split planes force RF return current around the cutout and radiate directly outside the housing regardless of how much ferrite inductance sits in series.

## Pre-Compliance DC-Bias Fixture & Component Qualification Workflow

Before freezing a BOM that relies on miniature ferrites under high-current RF power exits, run a quick DC-biased S21 test on the bench. Solder a candidate 0603 or 0805 bead across a 50-&Omega; microstrip coupon fitted with dual bias-tees capable of carrying up to 1.5 A DC from a current-limited lab supply while feeding `-10 dBm` RF from VNA Port 1 to Port 2. Record `|S21|` at 0 mA, 250 mA, 500 mA, and peak burst load across 10 MHz to 3 GHz.

A healthy shield-exit filter maintains at least `12 dB` of `|S21|` insertion loss across the target clock harmonic under peak load current and shifts its peak attenuation frequency by less than 35% between zero bias and operating bias. If peak insertion loss collapses by more than 6 dB under DC load—or if the resonance dip drops into a critical radio front-end band—step up immediately to a larger 0805 high-current ferrite package or replace the single inductor with a three-terminal feedthrough capacitor whose shunt attenuation stays invariant across DC current levels.

When debugging multi-rail PMIC outputs leaving a shared RF shield cavity, probe the return ground pour alongside each power rail rather than inspecting only the hot copper trace. If a 600-ohm ferrite blocks the 1.8 V rail effectively yet the downstream connector still radiates at 320 MHz, examine the ground stitch density within 2 mm of the exit tunnel. High-frequency return current trapped behind a long slot takes the lowest-impedance detour through nearby bypass capacitors back out the ground return pin of an adjacent GPIO header. Adding two 0.25 mm via-in-pad ground stitches immediately adjacent to the 10 nF exit capacitor shorts that return loop by 14 to 18 dB without touching the ferrite part number.
