---
title: "RF Current Clamp Calibration and Coax Choking Benchmarks"
seoTitle: "RF Current Clamp Calibration and Coax Choking Benchmarks"
description: "50-ohm jig calibration of RF current clamp transfer impedance Zt (1-400 MHz) and suppressing +12 dB coax common-mode artifacts with Mix-43 ferrite cores."
pubDate: 2027-04-10T14:47:19Z
updatedDate: 2027-04-10T14:47:19Z
authorId: "conducted-emc-desk"
category: "Automotive Harness"
standardRef: "CISPR 25"
takeaway: "Un-choked coaxial feed cables linking an RF current clamp to a spectrum analyzer pick up ambient bench fields, creating +12.4 dB phantom common-mode peaks near 88 MHz. Calibrating clamp transfer impedance Zt inside a 50-ohm jig and snapping three Mix-43 ferrite sleeves at 150 mm intervals pulls cable noise floors below 24 dBuA from 1 to 400 MHz. Always verify bare shorted-loop cable baseline before blaming a PCB harness."
chartImage: "/charts/common-mode-current-clamp-calibration-coaxial-ferrite-choking.webp"
ogImage: "/charts/common-mode-current-clamp-calibration-coaxial-ferrite-choking-og.jpg"
chartAlt: "Line chart plotting un-choked coax pickup versus Mix-43 ferrite-choked coax common-mode noise floor from 1 MHz to 400 MHz"
figcaption: "Measured phantom common-mode baseline on a 1.5-meter RG-316 probe coax comparing bare routing against triple Mix-43 snap-on ferrite choking at 150 mm spacing."
related:
  - "rf-current-probe-common-mode-cable-emissions-fix"
  - "automotive-can-fd-common-mode-choke-harness-radiation-fix"
faqs:
  - q: "How do I convert spectrum analyzer dBuV voltage into harness dBuA current?"
    a: "Subtract the clamp transfer impedance Zt in dB-ohms (measured in a 50-ohm calibration fixture) from the analyzer reading in dBuV: I(dBuA) = V(dBuV) - Zt(dB-ohm)."
  - q: "Why does touching the coax cable with a hand change the 90 MHz spectrum peak?"
    a: "Human body capacitance detunes common-mode standing waves flowing along the outer coax shield braid, proving the trace is dominated by coax pickup rather than true EUT harness current."
  - q: "How far from the current clamp should snap-on Mix-43 ferrites sit?"
    a: "Place the first choke roughly 100 to 150 mm behind the BNC connector of the clamp, followed by two additional beads spaced unevenly (150 mm and 240 mm) to damp half-wave cable resonances across 30-300 MHz."
  - q: "Can a thin solid RG-402 semi-rigid coax eliminate common-mode pickup completely?"
    a: "No. Even 100% solid copper outer braid still behaves as a receiving wire exterior antenna above 30 MHz if not broken into short non-resonant segments with ferrite impedance sleeves."
citations:
  - code: "CISPR 25"
    title: "CISPR 25 — Vehicles, Boats and Internal Combustion Engines — Radio Disturbance Characteristics"
    publisher: "IEC Webstore"
    url: "https://webstore.iec.ch/en/publication/64645"
  - code: "SAE J1113-1"
    title: "SAE J1113-1 — Electromagnetic Compatibility Measurement Procedures for Vehicle Components"
    publisher: "SAE International"
    url: "https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz"
  - code: "AN-139"
    title: "Analog Devices AN-139 — Common-Mode Choke and Measurement Grounding Techniques"
    publisher: "Analog Devices"
    url: "https://www.analog.com/en/resources/app-notes/an-139.html"
---

## Why Bare Coax Turns RF Current Clamps into FM-Band Antennas

Clamp-on RF current probes remain the fastest diagnostic tool for isolating which external cable—power, CAN FD, Ethernet, or sensor return—is radiating during <a href="https://webstore.iec.ch/en/publication/64645" rel="noopener noreferrer">CISPR 25 Class 5</a> and <a href="https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz" rel="noopener noreferrer">SAE J1113</a> pre-scans. When an engineer clamps a calibrated current probe 50 mm outside an ECU connector, the display frequently shows a clean broadband hump peaking by +12 dB between 60 and 110 MHz. Rework teams promptly add expensive common-mode chokes to the PCB harness, yet when re-measured with identical probe coax, the 88 MHz peak barely budges by 1.5 dB.

Touch the probe coaxial cable near the spectrum analyzer input with an ungloved hand: if the 88 MHz peak drops or shifts frequency by 8 dB, the analyzer is not reading harness noise inside the ferrite window. It is reading common-mode standing-wave current flowing down the outer braid of the un-choked coaxial measurement cable itself, coupling into the probe secondary winding or ground-bouncing across the analyzer chassis connector.

Under typical 1.5-meter bench cable lengths, the outer coax shield resonates as a quarter-wave monopole near 50 MHz and a half-wave dipole near 95 MHz against the benchtop return plane. Without breaking that outer shield current path via distributed ferrite impedance, pre-compliance clamp sweeps confound true PCB common-mode emissions with local bench antenna artifacts; check how clamp measurements inform shield exit filtering in our <a href="/notes/rf-current-probe-common-mode-cable-emissions-fix/">RF current probe troubleshooting case</a> and <a href="/notes/automotive-can-fd-common-mode-choke-harness-radiation-fix/">CAN FD common-mode choke analysis</a>.

## Measuring Transfer Impedance (Zt) in a 50-Ohm Calibration Jig

Before diagnosing any wire bundle, verify your clamp probe's exact transfer impedance `Zt` from 150 kHz to 400 MHz using a simple two-port VNA and a 50-&Omega; coaxial brass calibration fixture containing a continuous inner center rod:

`Zt (Ohms) = V_probe / I_line`

Because the VNA Source Port 1 drives a 50-&Omega; system terminated at the far end of the jig into a precision 50-&Omega; load (leaving total loop impedance around the calibration rod at `50 Ohm`), when Port 2 connects straight into the current clamp output, the forward transmission coefficient `S21` directly encodes transfer impedance:

`Zt (dB-ohm) = 20 * log10(50) + S21 (dB) = 34.0 + S21 (dB)`

For instance, a typical wideband clamp exhibiting `S21 = -20.0 dB` at 50 MHz delivers `Zt = 34.0 - 20.0 = +14.0 dB-ohm` (`5.0 Ohm` transfer impedance). Every decibel of probe calibration drift or coax insertion loss above 150 MHz maps linearly into `I (dBuA) = V (dBuV) - Zt (dB-ohm)`. Always store the measured 1601-point calibration table inside your bench post-processing script instead of guessing a flat 0 dB-ohm probe factor across the sweep.

<div class="emc-data-wrap">
<table>
  <caption>Bench Comparison of Coax Braid Choking vs. Phantom Pick-Up Artifacts (1.5 m RG-316 Feed Cable)</caption>
  <thead>
    <tr>
      <th scope="col">Probe Coax Setup</th>
      <th scope="col">Phantom Peak @ 88 MHz</th>
      <th scope="col">Cable Shield |Zcm| @ 100 MHz</th>
      <th scope="col">Hand-Touch Shift (dB)</th>
      <th scope="col">Repeatability Spread</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Bare RG-316 Coax (No Ferrites)</td>
      <td>36.6 dB&mu;A</td>
      <td>32 &Omega; (resonant)</td>
      <td>&plusmn; 8.4 dB</td>
      <td>&plusmn; 6.2 dB</td>
    </tr>
    <tr>
      <td>Single Mix-43 Core Near BNC</td>
      <td>31.2 dB&mu;A</td>
      <td>165 &Omega;</td>
      <td>&plusmn; 4.1 dB</td>
      <td>&plusmn; 3.5 dB</td>
    </tr>
    <tr>
      <td>Double Mix-43 + Double-Shielded RG-223</td>
      <td>26.0 dB&mu;A</td>
      <td>410 &Omega;</td>
      <td>&plusmn; 1.8 dB</td>
      <td>&plusmn; 1.6 dB</td>
    </tr>
    <tr>
      <td>Triple Asymmetric Mix-43 Cores (150/240/310 mm)</td>
      <td>24.2 dB&mu;A</td>
      <td>740 &Omega;</td>
      <td>&lt; 0.7 dB</td>
      <td>&plusmn; 0.9 dB</td>
    </tr>
  </tbody>
</table>
</div>

## Worked Example: Converting Readings and Sizing Coax Ferrite Spacing

Suppose an automotive module running a 5 Mbps CAN FD link sits 50 mm above a copper bench plane on foam insulators. A clamp probe feeds a spectrum analyzer via 1.5 m of RG-223 double-braided coax choked with three clamp-on Mix-43 cores:

1. **Null Baseline Validation:** First run the clamp jaws closed over air (not clamped around the CAN harness) 100 mm away from the module while powered on. Any reading above the analyzer thermal noise floor reveals radiated coupling directly into the clamp head or un-choked feed coax. Adding a third Mix-43 snap core 150 mm behind the clamp body drops that 88 MHz null baseline from `36.6 dBuA` down to `24.2 dBuA`—providing a clean `12.4 dB` diagnostic floor recovery.
2. **Staggering Ferrite Spacing:** Placing two ferrites at equal 250 mm intervals still lets shorter 250 mm sub-segments resonate near 300 MHz! Staggering clamp cores unevenly—for example at `150 mm`, `240 mm`, and `310 mm` moving away from the clamp head—breaks harmonic multiples simultaneously across 30 to 400 MHz per <a href="https://www.analog.com/en/resources/app-notes/an-139.html" rel="noopener noreferrer">Analog Devices common-mode isolation techniques</a>.
3. **True Harness Current Extraction:** Now clamp the jaws cleanly around both CANH and CANL wires together (excluding chassis ground). At 65 MHz, the analyzer displays `V_rx = 38.2 dBuV`. Reading our 50-&Omega; jig curve gives `Zt(65 MHz) = +14.6 dB-ohm`. Subtracting transfer impedance yields true common-mode harness current `I_cm = 38.2 - 14.6 = 23.6 dBuA` (`15.1 uA` RMS).

## Four Field Rules for Repeatable Clamp Sweeps

Keep pre-compliance clamp measurements comparable week-to-week across PCB layout revisions by locking these four physical habits:

- **Center the wire bundle inside the clamp window:** Eccentric wire positioning pressing flush against the split ferrite seam alters localized coupling inductance by 1.5-2.2 dB above 150 MHz. Insert a slotted polyethylene centering spacer inside wide jaws when probing thin single pairs.
- **Inspect split-core mating faces before clamping:** Dust or a 0.05 mm plastic burr trapped inside the clamp hinge introduces an air gap that drops low-frequency inductance below 5 MHz by 30%. Wipe mating ferrite faces gently with lint-free lens tissue and confirm a zero-gap snap click.
- **Keep coax orthogonal to the DUT harness:** Route the choked probe cable cleanly away from the DUT at a 90-degree angle straight downward toward the copper reference plane rather than running parallel beside the harness under test for 300 mm.
- **Account for probe insertion resistance (R_ins) on low-Z buses:** Clamp probes reflect roughly `0.5-1.5 Ohm` series impedance back onto the probed harness. On 50-&Omega; common-mode harnesses this insertion loss is negligible (&lt; 0.3 dB), yet directly probing a 1-&Omega; ground strap introduces significant impedance loading distortion.

## Comparing Ambient Short-Loop Artifacts vs. Differential Saturation Errors

Even after choking the coaxial cable properly, two secondary measurement errors can skew bench sweeps around high-power buck converters or traction inverters. First, high-amplitude low-frequency switching ripple (`100 kHz - 2 MHz`, carrying up to several amperes on battery feed wires) can drive small NiZn clamp cores toward partial magnetic saturation, temporarily depressing transfer impedance `Zt` at 50-100 MHz by `4-9 dB` right during peak current pulses. Verify core linearity by checking whether clamping around an isolated twisted return pair alone changes harmonic slopes compared with clamping hot plus return together.

Second, always run a baseline check with the clamp attached to a 100 mm shorting copper wire loop grounded only to the benchtop copper plane before starting any test day. If broadband `30-200 MHz` spikes remain within 6 dB of the EUT harness trace while the DUT itself is powered off, ambient FM stations or benchtop LED lighting power supplies are driving outer coax currents—requiring additional Mix-31 ferrites near the analyzer input connector before logging shield attenuation numbers.

Third, correlate every clamp-probe current sweep with a matching ground-plane voltage drop measurement across the PCB I/O connector shell when evaluating shield-can bonding fixes. Tightening perimeter solder fillets or snapping a copper-beryllium spring clip across a board edge can reduce shield-cavity electric radiation by 15 dB while leaving common-mode chassis current unchanged if return-plane splits sit between the digital ASIC and the connector pins. Logging both harness microamperes and connector shell bounce side by side keeps root-cause triage focused on actual common-mode drivers instead of over-designing mechanical covers.

Finally, archive raw `.csv` spectrum sweeps together with clamp serial number, transfer-impedance calibration file timestamp, number of ferrite cores installed, and exact distance from the EUT connector edge (typically `50 mm &plusmn; 5 mm`). Maintaining strict fixture traceability lets hardware compliance teams compare EVT, DVT, and PVT board spins months apart without mistaking probe-coax variance for genuine EMC layout improvements.
