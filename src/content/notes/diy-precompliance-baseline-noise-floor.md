---
title: "Pre-Compliance Baseline Noise Floor & Repeatability Checklist"
seoTitle: "Pre-Compliance Noise Floor & Repeatability | EMC Pretest"
description: "Isolate ambient bench noise, RBW/VBW settings, ground-plane bonding, and probe repeatability before logging CISPR 25 or FCC 15B sweeps."
pubDate: 2026-12-26T09:17:00Z
updatedDate: 2026-12-26T09:17:00Z
authorId: "conducted-emc-desk"
category: "Bench Pre-Compliance"
standardRef: "CISPR 25 / ANSI C63.4"
customPath: "/diy-precompliance-baseline-noise-floor/"
takeaway: "An unverified bench noise floor ruins every pre-compliance shield evaluation. Switching RBW from 100 kHz down to 10 kHz lowers displayed noise by 10 dB, while bonding LISNs and DUT harnesses onto a 1.0 mm copper reference sheet holds day-to-day sweep drift under +/-1.5 dB."
chartImage: "/charts/precompliance-dark-bench-lisn-setup.webp"
ogImage: "/charts/precompliance-dark-bench-lisn-setup-og.jpg"
chartAlt: "Dark EMC pre-compliance laboratory bench showing brushed metal LISN housing, braided coaxial interconnects, and ferrite chokes"
figcaption: "Benchtop LISN and coaxial choke setup arranged over a continuous metal ground sheet for repeatable pre-scan checks."
related:
  - "near-field-probe-loop-orientation-guide"
  - "lisn-impedance-stabilization-conducted-emissions-150khz-30mhz"
faqs:
  - q: "How much does narrowing spectrum analyzer RBW reduce bench thermal noise floor?"
    a: "Decreasing resolution bandwidth (RBW) by a factor of ten lowers thermal noise floor roughly 10 dB while preserving clean narrowband clock harmonic peaks."
  - q: "Why should a low-noise preamplifier never be left switched on ahead of strong conducted transients?"
    a: "Unfiltered low-frequency transients from switching regulators overload sensitive broadband LNAs, mixing fake third-order harmonics across the display."
  - q: "How can engineers verify whether a 120 MHz spike comes from ambient FM/VHF airwaves or the DUT?"
    a: "Power off the board while leaving probes, cables, and laptop USB bricks powered; any peak staying identical originates externally in ambient room interference."
  - q: "Why does grounding bench gear through bare oscilloscope leads skew repeatability by 10+ dB?"
    a: "Floating bench grounds shift common-mode cable resonance; clamping every LISN and probe return onto one unbroken ground plane stabilizes fixture impedance."
citations:
  - code: "CISPR 25 Ed. 5"
    title: "Vehicles, boats and internal combustion engines — Radio disturbance characteristics"
    publisher: "IEC / CISPR"
    url: "https://webstore.iec.ch/publication/5976"
  - code: "47 CFR 15B"
    title: "FCC Part 15 Subpart B Unintentional Radiators"
    publisher: "eCFR"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "IEC 61967-6"
    title: "Integrated Circuits — Magnetic Probe Measurement Method"
    publisher: "IEC"
    url: "https://webstore.iec.ch/publication/6204"
  - code: "IEEE Std 299"
    title: "Method for Measuring Electromagnetic Shielding Enclosures"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/4409/"
---

<p>Low-cost USB and benchtop spectrum analyzers reveal plenty of pre-compliance defects before formal chamber booking, yet sloppy fixture setup frequently generates fake 8–12 dB swings between Tuesday and Wednesday traces. Verifying system baseline floor separates genuine DUT shield improvements cleanly from ambient lab drift.</p>

<p>Before installing metal cans or changing filters under <a href="https://webstore.iec.ch/publication/5976" rel="noopener noreferrer">CISPR 25 conducted/radiated criteria</a>, log three repeatability gates across cables, analyzers, and ground reference sheets.</p>

## Analyzer Settings & Baseline Margin Diagnostic Matrix

<div class="emc-data-wrap">
<table>
  <caption>Bench Noise Floor Parameters and Recommended Diagnostic Targets</caption>
  <thead>
    <tr>
      <th scope="col">Control Parameter</th>
      <th scope="col">Poor Bench Default</th>
      <th scope="col">Controlled Pre-Scan Setting</th>
      <th scope="col">Noise Floor / Repeatability Gain</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Resolution Bandwidth (RBW)</td>
      <td>1 MHz wide sweep</td>
      <td>10 kHz – 120 kHz banded</td>
      <td>-10 to -20 dB lower thermal floor</td>
    </tr>
    <tr>
      <td>Input Attenuation + Preamp</td>
      <td>0 dB atten + Preamp ON</td>
      <td>10 dB atten + Limiter</td>
      <td>Eliminates analyzer mixer intermod</td>
    </tr>
    <tr>
      <td>Ground Sheet Bonding</td>
      <td>Floating rubber desk mat</td>
      <td>1.0 mm galvanized/copper sheet</td>
      <td>Reduces cable drift from 9 dB to &le;1.5 dB</td>
    </tr>
    <tr>
      <td>Ambient DUT-OFF Reference</td>
      <td>Skipped before DUT test</td>
      <td>Max-hold trace subtracted/saved</td>
      <td>Flags FM/cellular/SMPS room clutter</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full repeatability columns.</p>

## Building an Unbroken Reference Ground Plane Sheet

Wooden office benches shift parasitic capacitance whenever chairs or human arms move near coaxial leads. Lay down one unbroken aluminum or copper foil sheet bonded securely to the LISN ground lug and spectrum analyzer chassis shell via wide flat copper braid straps.

Run power harnesses consistently 50 mm above insulated dielectric foam spacers along fixed painted alignment guides. Consistent spatial routing locks fixture transmission impedance cleanly within +/-1.5 dB across weekly engineering spins compared with loose dangling alligator leads.

<figure class="emc-fig">
  <img src="/charts/precompliance-ground-plane-copper-sheet.webp" alt="Copper-aluminum reference ground plane sheet over an insulated EMC bench mat wired with SMA bulkhead connectors" width="1280" height="720" loading="lazy" decoding="async" />
  <figcaption>Continuous bench ground reference sheet stabilized with coaxial bulkhead terminations and fixed harness routing height.</figcaption>
</figure>

## Checking Spectrum Analyzer Compression & Overload Limits

### Separating True Harmonics From Mixer Distortion

Whenever low-frequency SMPS currents drive high peak pulses into an unprotected 50-ohm input port, internal mixer saturation spawns dense harmonic combs every 20 MHz. Insert a clean `10 dB` inline coaxial attenuator on the analyzer port and observe whether suspected emission lines drop by exactly 10 dB or by 20–30 dB.

True DUT emissions always track linear 1:1 with inserted attenuation, whereas mixer artifacts plummet faster. Consult our <a href="/near-field-probe-loop-orientation-guide/">near-field probe orientation guide</a> alongside <a href="/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/">conducted LISN separation notes</a> before adjusting component BOMs.

## Five-Step Daily Pre-Compliance Verification Gate

1. **Measure Analyzer + Terminated Cable Thermal Noise Floor (50-ohm load):** Confirm flat instrument floor stays cleanly >=10 dB below target <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15" rel="noopener noreferrer">FCC Part 15B</a> margin lines across 30–1,000 MHz.
2. **Sweep Open Bench With DUT Powered OFF (Probes Connected):** Save ambient FM broadcast, LED room lighting, and bench SMPS supply spurs directly as reference gray trace.
3. **Run One Known-Good Comb Generator Reference Check:** Verify amplitude repeatability within +/-1.5 dB at 100 MHz, 400 MHz, and 1 GHz before touching DUT shield cans.
4. **Lock Probe Cable Choke Positions:** Tape probe ferrite collars identically each session so coax dipole pickup never contaminates <a href="/calculator/">cavity cutoff comparisons</a>.
