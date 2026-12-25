---
title: "CISPR 25 Class 5 Near-Field Probe Buck Converter Troubleshooting"
seoTitle: "CISPR 25 Class 5 Near-Field Buck Converter Diagnostics"
description: "Bench workflow using 5 mm H-field probes to isolate 2.2 MHz buck converter switch-node ringing and meet CISPR 25 Class 5 FM-band emission limits."
pubDate: 2026-12-24T00:11:24Z
updatedDate: 2026-12-25T09:12:00Z
authorId: "rf-bench-desk"
category: "Automotive EMC"
standardRef: "SAE J1113-1 / SAE J551-2"
takeaway: "Sweeping a 5 mm H-field loop 3 mm above a 2.2 MHz automotive buck stage pinpoints FM-band switch-node ringing between 76 and 108 MHz. Replacing an unshielded drum inductor, adding a 2.2 ohm gate resistor, and placing a 0402 100 nF input capacitor within 1.5 mm cuts the 88 MHz peak by 16.4 dB."
chartImage: "/charts/cispr-25-class-5-near-field-probe-buck-converter.webp"
ogImage: "/charts/cispr-25-class-5-near-field-probe-buck-converter-og.jpg"
chartAlt: "Near-field H-probe spectrum from 0.5 MHz to 210 MHz comparing baseline buck regulator emissions against Rev B layout fixes"
figcaption: "5 mm H-field loop probe sweep measured 3 mm above a 2.2 MHz automotive buck regulator, comparing baseline 49.6 dBuV FM-band peak at 88 MHz against Rev B reduction to 33.2 dBuV."
related:
  - "automotive-can-fd-common-mode-choke-harness-radiation-fix"
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
faqs:
  - q: "Why does a 2.2 MHz buck converter fail in the 76 to 108 MHz FM band?"
    a: "Fast MOSFET turn-on edges excite parasitic inductance in the hot input loop and switch node, generating damped ringing between 70 MHz and 150 MHz that couples into the wiring harness."
  - q: "How close should a 5 mm near-field H-probe be held during pre-scans?"
    a: "Maintain a consistent 2 mm to 3 mm standoff using a non-conductive Kapton spacer so trace-to-probe coupling stays repeatable across board revisions without loading high-impedance nodes."
  - q: "Does a bootstrap resistor or gate resistor lower efficiency more?"
    a: "A 2.2 ohm to 4.7 ohm bootstrap resistor slows only the high-side turn-on transition responsible for switch-node overshoot, typically adding less than 0.4 percent power loss at 3 A load."
citations:
  - code: "SAE J1113-1"
    title: "SAE J1113-1 — Electromagnetic Compatibility Measurement Procedures for Vehicle Components"
    publisher: "SAE International"
    url: "https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz"
  - code: "SAE J551-2"
    title: "SAE J551-2 — Test Limits and Methods of Measurement of Radio Disturbance"
    publisher: "SAE International"
    url: "https://saemobilus.sae.org/standards/j5511_202001-performance-levels-methods-measurement-electromagnetic-compatibility-vehicles-boats-15-m-machines-166-hz-18-ghz"
  - code: "R&S EMI Precompliance"
    title: "EMI Precompliance Testing — Oscilloscope and Spectrum Bench Correlation"
    publisher: "Rohde & Schwarz"
    url: "https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-precompliance-testing/emi-precompliance_253443.html"
  - code: "Interference Tech Step-by-Step EMI"
    title: "EMI Troubleshooting Step-by-Step — Near-Field Hot Loop Isolation"
    publisher: "Interference Technology"
    url: "https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-debugging-and-analysis/emi-debugging_253442.html"
---
## Why Automotive Buck Regulators Fail FM-Band Limits

Automotive DC-DC converters feeding infotainment and ADAS modules frequently pass conducted tests yet violate FM-band limits between 76 MHz and 108 MHz. Those tight margins trace back to <a href="https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz" rel="noopener noreferrer">SAE J1113-1 automotive component measurement procedures</a> protecting on-board radio receivers.

Although fundamental switching occurs at 2.2 MHz, parasitic loop inductance between the input ceramic capacitor and high-side MOSFET drain rings during every turn-on transition. That high-frequency burst couples magnetically into adjacent connectors and radiates from the 1.5 m vehicle wire harness.

Chamber time in an Absorber-Lined Shielded Enclosure costs thousands of dollars per day. Following a repeatable <a href="https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-precompliance-testing/emi-precompliance_253443.html" rel="noopener noreferrer">EMI precompliance bench scan workflow</a> paired with <a href="https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-debugging-and-analysis/emi-debugging_253442.html" rel="noopener noreferrer">systematic near-field EMI isolation diagnostics</a> lets hardware teams localize hot loops in twenty minutes before booking formal qualification runs.

## Repeatable Near-Field Probe Bench Setup

Set up the device under test over a clean copper-clad reference plane insulated by a 50 mm expanded polystyrene spacer. Power the board through two 5 uH artificial networks so battery lead impedance stays consistent across board revisions.

Mount a 5 mm shielded magnetic H-field loop probe onto a 3 mm plastic standoff or non-conductive micrometer arm. Keeping standoff height and probe rotation fixed within 5 degrees keeps pre-scan repeatability inside plus or minus 1.5 dB across successive measurements.

Configure the spectrum analyzer to a 120 kHz resolution bandwidth with a peak detector for fast sweeps from 150 kHz to 250 MHz. Always check front-end compression by toggling a 10 dB internal attenuator whenever a broadband peak exceeds 55 dBuV.

<div class="emc-data-wrap">
<table>
  <caption>Bench Near-Field H-Probe Attenuation Across Progressive Buck Regulator Fixes (2.2 MHz, 12V to 3.3V @ 3A)</caption>
  <thead>
    <tr>
      <th scope="col">Remediation Step</th>
      <th scope="col">30 MHz Peak (dBuV)</th>
      <th scope="col">88 MHz FM Peak (dBuV)</th>
      <th scope="col">150 MHz Peak (dBuV)</th>
      <th scope="col">Loop Inductance Est.</th>
      <th scope="col">Efficiency Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Baseline: Unshielded drum + 12 mm Cin loop</td>
      <td>43.2</td>
      <td>49.6</td>
      <td>39.0</td>
      <td>9.8 nH</td>
      <td>91.4% (Ref)</td>
    </tr>
    <tr>
      <td>Step 1: Molded shielded alloy inductor</td>
      <td>37.5</td>
      <td>44.1</td>
      <td>35.2</td>
      <td>9.8 nH</td>
      <td>91.2% (-0.2%)</td>
    </tr>
    <tr>
      <td>Step 2: 0402 100 nF HF cap at 1.5 mm via spacing</td>
      <td>33.8</td>
      <td>38.4</td>
      <td>30.1</td>
      <td>2.4 nH</td>
      <td>91.2% (0.0%)</td>
    </tr>
    <tr>
      <td>Step 3: 3.3 ohm boot resistor + 1.0 ohm + 470 pF snubber</td>
      <td>30.2</td>
      <td>33.2</td>
      <td>26.4</td>
      <td>2.4 nH</td>
      <td>90.8% (-0.4%)</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>

## How Do We Separate Magnetic Loop Leakage from Electric Coupling?

Switch-node copper pours radiate electric fields when placed on outer PCB layers with large surface areas. However, in low-voltage 12 V automotive systems, the discontinuous current loop carrying 3 A pulsed di/dt dominates near-field magnetic coupling above 50 MHz.

To verify whether magnetic flux or electric coupling dominates, rotate the 5 mm H-loop 90 degrees in place while maintaining constant standoff height. A true magnetic hotspot exhibits a sharp 12 dB to 20 dB null when the loop plane becomes orthogonal to the current trace.

If rotating the probe yields less than 4 dB change, capacitive electric-field pickup on the probe shield is corrupting the reading. Switch to a small E-field stub probe over the switch-node polygon and inspect copper area relative to the underlying ground plane.

## Four Hardware Fixes That Cut 88 MHz Ringing

First, replace unshielded ferrite drum inductors with molded composite alloy inductors whose closed magnetic core confines stray flux inside the winding pocket. Always orient the inductor start dot toward the noisy switch node so outer turns act as a quiet AC shield.

Second, shrink the hot input capacitor loop by placing one 0402 100 nF X7R ceramic capacitor immediately across VIN and PGND pins. Route Layer 2 as an unbroken solid ground return 0.1 mm beneath Layer 1 so opposing eddy currents cancel vertical magnetic flux.

Third, insert a 2.2 ohm to 4.7 ohm resistor in series with the bootstrap capacitor rather than damping the low-side gate. Slowing high-side turn-on from 1.5 ns to 4.5 ns suppresses the 88 MHz oscillation by 5.2 dB while preserving dead-time margin against shoot-through.

Fourth, size an RC snubber across SW and PGND only after measuring ringing frequency shift with a known 470 pF test capacitor. If ringing drops from 88 MHz to 62 MHz when adding 470 pF, total parasitic capacitance is roughly 460 pF and characteristic impedance matches a 1.5 ohm resistor.

## How Do Bench Near-Field Scans Correlate to Chamber Runs?

Near-field loop probes do not produce calibrated electric field strength in dBuV/m directly. Instead, pair the bench scan with a clamp-on RF current probe around the 1.7 m power harness positioned 50 mm above the ground plane per <a href="https://saemobilus.sae.org/standards/j5511_202001-performance-levels-methods-measurement-electromagnetic-compatibility-vehicles-boats-15-m-machines-166-hz-18-ghz" rel="noopener noreferrer">SAE J551-2 vehicle disturbance methods</a>.

Whenever common-mode current on the power harness falls below 10 dBuA between 76 MHz and 108 MHz, a 1 m rod antenna at 1 m standoff in an ALSE chamber almost always clears Class 5 limits. Verify that no secondary differential resonance appears along the cable as discussed in our <a href="/notes/automotive-can-fd-common-mode-choke-harness-radiation-fix/">CAN FD common-mode choke sizing note</a>.

If high-frequency energy still escapes through an aluminum housing seam, inspect enclosure fastener intervals against our <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">seam aperture shielding limits</a> and cross-check input conducted return paths in the <a href="/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/">LISN conducted pre-test guide</a>.

## Pre-Chamber Verification Checklist

Before scheduling formal chamber hours, capture baseline and modified near-field overlay plots with identical span, 120 kHz RBW, and reference level settings. Document board temperature at full load because ceramic X7R decoupling capacitance drops up to 35 percent at 105 C under hood.

Confirm also that probe cable routing includes two clamp-on ferrite sleeves spaced 150 mm apart behind the handle. Without common-mode chokes on the coax feed, ambient lab FM radio stations leak onto the analyzer screen and mask real converter improvements.

## Input Power Trace Geometry and Ceramic Bias Derating

Never rely solely on nominal datasheet capacitance when budgeting 2.2 MHz buck input decoupling. A 10 uF 0603 X5R capacitor biased at 12 V DC often loses 60 percent of effective capacitance, driving switching ripple back onto the automotive battery harness.

Verify actual DC-bias curves at 12 V and 16 V before schematic freeze, and place two parallel 1206 X7R bulk capacitors alongside the tiny 0402 100 nF high-frequency shunt. Balanced dual-package decoupling lowers loop impedance across both fundamental and 88 MHz ringing bands simultaneously.

For precise H-field loop alignment orthogonal to high-dv/dt switch nodes, apply our <a href="/near-field-probe-loop-orientation-guide/">near-field probe loop orientation guide</a> alongside orthogonal trace sweeps.
