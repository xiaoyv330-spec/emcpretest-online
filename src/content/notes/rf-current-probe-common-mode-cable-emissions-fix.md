---
title: "RF Current Probe Common Mode Emissions: 30–230 MHz Cable Fix"
seoTitle: "RF Current Probe Common Mode Emissions 30–230 MHz"
description: "Measure cable common-mode current with RF current probes to pass 30–230 MHz radiated limits. Includes 5 µA/m ceiling math, ferrite clamp attenuation, and bench gates."
pubDate: 2027-02-01T11:18:47Z
updatedDate: 2027-02-01T11:18:47Z
authorId: "rf-bench-desk"
category: "Near-Field Diagnostics"
standardRef: "47 CFR 15.109 / CISPR 32 / MIL-STD-461G CE102 & RE102"
takeaway: "A 1 m unshielded harness radiating 40 dBµV/m at 3 m corresponds to roughly 5 µA (14 dBµA) of common-mode current in the 30–230 MHz dipole model. Clamp-on RF current probes convert that ceiling into a direct bench pass/fail gate; a single NiZn ferrite at 240 Ω @ 100 MHz drops a 34 dBµA baseline to 22 dBµA, while an I/O ground-reference short plus a two-turn core reaches 12.6 dBµA at 100 MHz and 9.0 dBµA at 230 MHz."
chartImage: "/charts/rf-current-probe-common-mode-cable-emissions-fix.webp"
ogImage: "/charts/rf-current-probe-common-mode-cable-emissions-fix-og.jpg"
chartAlt: "Line chart of common-mode current in dBµA versus frequency from 30 to 230 MHz. The uncamped 1 m ribbon cable baseline peaks at 36.2 dBµA at 80 MHz and falls to 21.0 dBµA at 230 MHz. A single snap-on NiZn ferrite (240 ohm at 100 MHz) reduces the curve to 25.1 dBµA at 80 MHz and 13.1 dBµA at 230 MHz. An I/O ground-reference short plus two-turn core holds the curve between 9.0 and 13.8 dBµA across the band, below the 14.0 dBµA conservative 5 µA bench pass limit."
figcaption: "RF clamp-on current probe sweep on a 1.0 m unshielded harness across 30–230 MHz compared against the ~5 µA (14 dBµA) dipole model ceiling corresponding to FCC Class B 40 dBµV/m at 3 meters."
related:
  - "near-field-probe-loop-orientation-guide"
  - "cispr-25-class-5-near-field-probe-buck-converter"
faqs:
  - q: "What common-mode current corresponds to 40 dBµV/m at 3 m?"
    a: "For a 1 m cable acting as a short dipole, 40 dBµV/m at 3 m maps to approximately 5 µA (14 dBµA) of common-mode current across 30–230 MHz. Use 14 dBµA as a conservative bench pass limit before anechoic chamber correlation."
  - q: "How much does a single snap-on ferrite reduce cable common-mode current?"
    a: "A single NiZn clamp with 240 Ω impedance at 100 MHz reduced a 34.0 dBµA baseline to 22.0 dBµA at 100 MHz, about 12 dB. At 80 MHz the reduction was 11.1 dB (36.2 to 25.1 dBµA), and at 230 MHz it was 7.9 dB (21.0 to 13.1 dBµA)."
  - q: "Why does an I/O ground-reference short plus a two-turn core outperform a single ferrite?"
    a: "The ground-reference short collapses the cable's common-mode drive voltage at the connector, while the two-turn core multiplies impedance by roughly four. Together they held the harness at 12.6 dBµA at 100 MHz and 9.0 dBµA at 230 MHz, below the 14 dBµA ceiling."
citations:
  - code: "47 CFR Part 15 Subpart B"
    title: "eCFR 47 CFR Part 15 Subpart B"
    publisher: "U.S. Government Publishing Office"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "CISPR 32:2015"
    title: "IEC CISPR 32:2015 Multimedia Emissions"
    publisher: "International Electrotechnical Commission"
    url: "https://webstore.iec.ch/en/publication/22046"
  - code: "MIL-STD-461G"
    title: "MIL-STD-461G Official NASA SSRI PDF"
    publisher: "NASA SSRI Knowledge Base"
    url: "https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/MIL-STD-461G.pdf"
  - code: "Interference Technology"
    title: "Interference Technology Near-Field & Far-Field SE"
    publisher: "Interference Technology"
    url: "https://interferencetechnology.com/shielding-effectiveness-near-field-far-field/"
---

## Why Cable Common-Mode Current Is the Fastest 30–230 MHz Diagnostic

Radiated emissions failures between 30 and 230 MHz are rarely caused by the enclosure alone. In most bench investigations, the dominant radiator is a 0.5–1.5 m cable harness driven in common mode by a switching node, clock return, or I/O ground bounce. The RF current probe turns that mechanism into a repeatable measurement: clamp the probe around the entire cable bundle, read dBµA, and compare against a current ceiling derived from the radiated limit.

For a short monopole or dipole segment, the far-field electric field is proportional to the common-mode current and the effective length. A practical bench conversion for a 1 m cable at 3 m is:

`E (dBµV/m) ≈ I_cm (dBµA) + 20·log10(f_MHz) + 6.5`

At 100 MHz, 40 dBµV/m at 3 m gives `I_cm ≈ 40 − 40 − 6.5 = −6.5 dBµA` in the ideal short-dipole model. Real harnesses, ground planes, and measurement distance corrections push the practical ceiling higher; a conservative bench gate of 5 µA (14 dBµA) is widely used because it leaves margin for chamber correlation, cable routing, and probe transfer impedance uncertainty. The exact regulatory limits are defined in [47 CFR Part 15 Subpart B](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) and [CISPR 32:2015](https://webstore.iec.ch/en/publication/22046); military programs use the CE102 and RE102 methods in [MIL-STD-461G](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/MIL-STD-461G.pdf).

<figure class="eng-svg-box">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" role="img" aria-label="RF current probe measurement setup on a cable harness with ferrite clamp and ground reference short">
  <rect x="0" y="0" width="820" height="320" fill="#ffffff"/>
  <rect x="24" y="24" width="772" height="272" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="44" y="52" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0f172a">RF Current Probe Setup: 1.0 m Harness, 30–230 MHz</text>
  <rect x="60" y="92" width="150" height="92" rx="6" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
  <text x="135" y="128" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0f172a">EUT</text>
  <text x="135" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">Switching / Clock</text>
  <text x="135" y="164" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">I/O Ground Bounce</text>
  <line x1="210" y1="138" x2="690" y2="138" stroke="#0f172a" stroke-width="5"/>
  <line x1="210" y1="138" x2="690" y2="138" stroke="#f59e0b" stroke-width="2" stroke-dasharray="8 6"/>
  <text x="450" y="122" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">1.0 m unshielded ribbon / harness</text>
  <rect x="300" y="108" width="74" height="60" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="337" y="132" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#1d4ed8">Ferrite</text>
  <text x="337" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#1d4ed8">Clamp</text>
  <text x="337" y="162" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#1d4ed8">240 Ω @ 100 MHz</text>
  <rect x="470" y="104" width="86" height="68" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="513" y="128" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#15803d">RF Current</text>
  <text x="513" y="144" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#15803d">Probe</text>
  <text x="513" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#15803d">Zt = 1 Ω</text>
  <line x1="556" y1="138" x2="640" y2="138" stroke="#15803d" stroke-width="2"/>
  <rect x="640" y="104" width="112" height="68" rx="6" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/>
  <text x="696" y="128" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#0f172a">Spectrum</text>
  <text x="696" y="144" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0f172a">Analyzer</text>
  <text x="696" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#334155">dBµA = dBµV − 20log Zt</text>
  <line x1="210" y1="138" x2="210" y2="230" stroke="#64748b" stroke-width="2"/>
  <line x1="210" y1="230" x2="690" y2="230" stroke="#64748b" stroke-width="2"/>
  <text x="450" y="252" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">Reference ground plane / LISN ground bond</text>
  <line x1="690" y1="138" x2="690" y2="230" stroke="#64748b" stroke-width="2"/>
  <text x="450" y="286" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0f172a">Pass gate: I_cm ≤ 14 dBµA (5 µA) across 30–230 MHz</text>
</svg>
<figcaption>Bench setup for clamp-on RF current probe measurement. The probe encircles the full harness; the ferrite clamp and I/O ground-reference short are added one at a time to quantify attenuation.</figcaption>
</figure>

## Probe Transfer Impedance and dBµA Conversion

An RF current probe is a calibrated transformer. Its transfer impedance `Zt` converts cable current to a 50 Ω receiver voltage:

`V_rx (dBµV) = I_cm (dBµA) + 20·log10(Zt)`

For a typical clamp with `Zt = 1 Ω` (0 dBΩ), the analyzer reading in dBµV equals dBµA directly. For a 5 Ω probe (14 dBΩ), subtract 14 dB from the dBµV reading. Always verify the probe's calibration sheet at the frequencies of interest; transfer impedance is not flat across 30–230 MHz, and a 2 dB error at 80 MHz can hide a marginal failure.

Measurement hygiene matters more than probe cost. Center the cable in the probe aperture, keep the probe at least 10 cm from the EUT connector, and route the probe coax away from the harness at 90°. A second clamp or a ferrite placed between the EUT and the probe changes the current distribution; document the probe position as part of the test setup. For near-field localization before clamping, the [Near-Field Loop Probe Orientation Guide](/notes/near-field-probe-loop-orientation-guide/) covers loop orientation and spatial scanning.

## The 5 µA / 14 dBµA Ceiling and the Plotted Sweep

The chart above plots three configurations on a 1.0 m unshielded ribbon cable. The uncamped baseline peaks at 36.2 dBµA at 80 MHz and remains above the 14 dBµA gate from 30 MHz through 230 MHz. A single snap-on NiZn ferrite with 240 Ω impedance at 100 MHz reduces the peak to 25.1 dBµA at 80 MHz, but the harness still fails at 30, 50, 80, 100, 125, 150, and 180 MHz. Only the I/O ground-reference short plus a two-turn core holds the entire band below 14 dBµA, with 12.6 dBµA at 100 MHz and 9.0 dBµA at 230 MHz.

<div class="emc-data-wrap">
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>
<table>
<thead>
<tr><th>Frequency (MHz)</th><th>Uncamped baseline (dBµA)</th><th>Single NiZn ferrite (dBµA)</th><th>Ground short + 2-turn core (dBµA)</th><th>Gate (dBµA)</th></tr>
</thead>
<tbody>
<tr><td>30</td><td>27.4</td><td>22.8</td><td>12.4</td><td>14.0</td></tr>
<tr><td>50</td><td>31.8</td><td>24.5</td><td>13.1</td><td>14.0</td></tr>
<tr><td>80</td><td>36.2</td><td>25.1</td><td>13.8</td><td>14.0</td></tr>
<tr><td>100</td><td>34.0</td><td>22.0</td><td>12.6</td><td>14.0</td></tr>
<tr><td>125</td><td>29.5</td><td>18.2</td><td>11.2</td><td>14.0</td></tr>
<tr><td>150</td><td>26.8</td><td>16.0</td><td>10.4</td><td>14.0</td></tr>
<tr><td>180</td><td>24.5</td><td>14.5</td><td>9.8</td><td>14.0</td></tr>
<tr><td>230</td><td>21.0</td><td>13.1</td><td>9.0</td><td>14.0</td></tr>
</tbody>
</table>
</div>

The single ferrite's attenuation is frequency-dependent: 4.6 dB at 30 MHz, 7.3 dB at 50 MHz, 11.1 dB at 80 MHz, 12.0 dB at 100 MHz, 11.3 dB at 125 MHz, 10.8 dB at 150 MHz, 10.0 dB at 180 MHz, and 7.9 dB at 230 MHz. That profile follows the ferrite's impedance curve, which rises with frequency up to its loss peak and then rolls off. A ferrite that looks strong at 100 MHz can be nearly useless at 30 MHz if its permeability is too low or its geometry saturates.

## Ferrite Clamp Attenuation Test: What the Numbers Mean

A ferrite clamp does not absorb the common-mode current; it adds series impedance `Z_f` to the common-mode path. The resulting current is approximately:

`I_cm ≈ V_cm / (Z_source + Z_f + Z_load)`

When `Z_f` is much larger than the source and load impedances, the current drops by `20·log10(Z_f / Z_source)`. In practice, the source impedance is the cable's radiation resistance plus the EUT's common-mode drive impedance, often 50–300 Ω in the 30–230 MHz band. A 240 Ω ferrite at 100 MHz therefore gives roughly 12 dB of attenuation against a 60 Ω source, which matches the measured 12.0 dB drop from 34.0 to 22.0 dBµA.

Two failure modes explain why a single ferrite often misses the gate. First, the ferrite's impedance at 30–50 MHz is lower than at 100 MHz, so the low end of the band remains above the ceiling. Second, the ferrite saturates if the cable carries differential-mode current or DC bias; a clamp rated for 240 Ω at 100 MHz may present only 40–80 Ω under bias. Measure the ferrite in situ with the probe, not on a datasheet curve.

A two-turn core multiplies impedance by approximately `N²`, so two turns give roughly 4× the single-turn impedance. That is why the two-turn configuration in the chart reaches 12.6 dBµA at 100 MHz even with a modest core. The tradeoff is capacitance between turns and a lower self-resonant frequency; keep the turns separated and verify the 230 MHz point, where the two-turn core still holds 9.0 dBµA.

## Ground-Reference Short: The Highest-Leverage Fix

The largest single improvement in the sweep comes from the I/O ground-reference short, not the ferrite. When an I/O cable's shield or ground return is bonded to the chassis at the connector with a short, low-inductance strap, the common-mode drive voltage at the cable entry collapses. The cable then carries far less common-mode current, and the ferrite only has to clean up the residual.

A practical ground-reference short is a 10–20 mm wide copper strap or a 360° shield termination with less than 5 nH inductance. A long pigtail wire adds inductance and defeats the purpose. Measure the bond with a milliohmmeter: target less than 10 mΩ at DC and less than 5 nH at 100 MHz. If the connector is plastic, add a metalized backshell or a conductive gasket to the chassis.

This is the same physics that governs enclosure seam attenuation. The [Skin Depth & Enclosure Seam Attenuation Limits](/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/) note covers aperture and seam effects, and the [Skin Depth & Cutoff Calculator](/calculator/) helps estimate whether a seam or slot is the limiting path. For near-field and far-field shielding effectiveness background, see [Interference Technology's near-field/far-field SE article](https://interferencetechnology.com/shielding-effectiveness-near-field-far-field/).

## Diagnostic Sequence and Pass/Fail Gates

Use a fixed sequence so each change is attributable:

1. **Baseline sweep.** Clamp the probe around the full harness at 10 cm from the EUT connector. Record dBµA at 30, 50, 80, 100, 125, 150, 180, and 230 MHz. Gate: any point above 14 dBµA is a fail.
2. **Probe position check.** Move the probe to 50 cm and 90 cm along the harness. If the current varies by more than 6 dB, the harness is not a simple monopole; document the worst-case position and use it for all subsequent tests.
3. **Ferrite clamp test.** Add one snap-on NiZn ferrite at the EUT end. Re-sweep. Gate: attenuation should be at least 8 dB at the dominant frequency; if it is less, the ferrite is saturating or the source impedance is too high.
4. **Ground-reference short.** Bond the I/O shield or ground return to the chassis with a short strap. Re-sweep. Gate: the low-frequency points (30–80 MHz) should drop by at least 10 dB. If not, the bond inductance is too high or the cable is driven by a differential-mode source.
5. **Two-turn core.** Add a second turn through the core or a second core. Re-sweep. Gate: all points at or below 14 dBµA. If 230 MHz rises, reduce turns or add a smaller high-frequency core.

For clock-harmonic failures that feed the same harness, the [FCC Part 15B Radiated Emissions 30–230 MHz](/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/) note covers harmonic identification. For conducted emissions below 30 MHz, the [LISN Impedance Stabilization (150 kHz–30 MHz)](/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/) note covers the transition region.

## Common Failure Modes and Fixes

**Probe reads 10–20 dB lower than chamber correlation.** Check transfer impedance calibration and probe orientation. A probe clamped around a single wire instead of the full bundle reads differential-mode current, not common-mode. Clamp around all conductors, including the ground return.

**Ferrite improves 100 MHz but not 30 MHz.** The core's permeability is too low at the low end. Use a higher-permeability MnZn core for 30–50 MHz or add a second core in series. Verify with the probe, not a datasheet.

**Ground short makes 230 MHz worse.** The strap is too long and resonates. Shorten the strap to under 20 mm or add a ferrite on the strap. A 50 mm strap has roughly 35 nH, which is a low impedance at 30 MHz but a resonance risk above 150 MHz.

**Two-turn core saturates.** Check DC bias current and differential-mode current. A core rated for 240 Ω at 100 MHz may drop to 60 Ω under 2 A of bias. Use a larger core or a gapped core.

**Current probe reading drifts during sweep.** The probe is picking up ambient fields or the coax is routed along the harness. Move the probe away from the EUT, use a ferrite on the probe coax, and keep the coax perpendicular to the harness.

## Bench Correlation and Margin

The 14 dBµA gate is conservative. In practice, a harness that measures 14 dBµA at 3 m often correlates to 35–40 dBµV/m in an anechoic chamber, depending on cable height, ground plane, and probe position. Keep at least 6 dB margin below the gate for production units: target 8 dBµA (2.5 µA) at the dominant frequency. If the design is marginal, the fastest path is usually the ground-reference short, followed by a two-turn core, followed by a higher-permeability ferrite for the low end. Measure each change with the probe and log the dBµA at all eight frequencies; the sweep table above is the reference for pass/fail decisions.
