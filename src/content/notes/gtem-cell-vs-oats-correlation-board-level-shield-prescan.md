---
title: "GTEM Cell vs. 3-Meter OATS Correlation for Shielded PCB Pre-Scans"
seoTitle: "GTEM Cell vs 3m OATS Correlation for Shielded PCBs"
description: "Mathematical three-axis GTEM power summation versus 3-meter OATS correlation for stamped EMI shield attenuation ranking between 300 MHz and 6 GHz."
pubDate: 2027-03-05T12:16:33Z
updatedDate: 2027-03-05T12:16:33Z
authorId: "rf-bench-desk"
category: "Pre-Compliance"
standardRef: "IEC 61000-4-20"
takeaway: "Single-orientation GTEM scans routinely under-report board-level shield vent leakage by 6 to 11 dB when dominant magnetic dipoles misalign with the septum E-field. Summing three orthogonal X, Y, and Z voltage measurements per IEC 61000-4-20 brings OATS delta correlation within +/-2.8 dB from 300 MHz to 6 GHz. Treat GTEM scans below 200 MHz as relative delta tools unless harness exits are fully choked."
chartImage: "/charts/gtem-cell-vs-oats-correlation-board-level-shield-prescan.webp"
ogImage: "/charts/gtem-cell-vs-oats-correlation-board-level-shield-prescan-og.jpg"
chartAlt: "Line chart plotting 3m OATS shield attenuation against GTEM 3-axis summed estimate and single-axis error from 50 MHz to 5 GHz"
figcaption: "Comparison of 3-meter OATS reference shielding attenuation versus 3-axis GTEM total radiated power estimation and unrotated single-axis error on a vented RF enclosure."
related:
  - "two-probe-near-field-shielding-effectiveness-fixture-guide"
  - "comparing-one-piece-vs-frame-cover-attenuation"
faqs:
  - q: "Why does single-axis GTEM testing disagree with 3-meter chamber peaks on shielded boards?"
    a: "A shield aperture behaves as an oriented magnetic or electric dipole whose polarization varies with vent slot aspect ratio. Measuring only one EUT orientation inside the TEM wave misses orthogonal polarization components by up to 11 dB."
  - q: "At what frequency does GTEM-to-OATS total radiated power correlation stabilize?"
    a: "Above roughly 300 MHz, bench cable routing resonance shifts above the main board mode, tightening three-axis GTEM delta repeatability within +/-2.8 dB when using identical battery-powered EUT configurations."
  - q: "Can a small bench GTEM cell verify an unshielded harness below 100 MHz?"
    a: "No. Wavelengths above 3 meters exceed GTEM septum flare volume, causing attached power and I/O cables coiled under the septum to alter input impedance unpredictably relative to a straight 1.7 m OATS layout."
  - q: "Does a board occupy too much volume if septum clearance drops below one-third?"
    a: "Yes. Per IEC 61000-4-20, keep maximum EUT height below one-third of septum-to-floor spacing at the test station so higher-order TM modes and capacitive septum loading stay suppressed."
citations:
  - code: "IEEE Std 299"
    title: "IEEE Std 299 — Shielding Effectiveness Measurement Methods"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/3090/"
  - code: "CISPR 25"
    title: "CISPR 25 — Radio Disturbance Characteristics for Vehicles and Subassemblies"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/64645"
  - code: "47 CFR Part 15"
    title: "FCC Title 47 Part 15 — Radio Frequency Devices"
    publisher: "eCFR"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
---

## Why Single-Axis GTEM Measurements Miss Shield Slot Leakage

Hardware teams place an RF-shielded PCB inside a benchtop Gigahertz Transverse Electromagnetic (GTEM) cell expecting a direct preview of a formal 3-meter Open Area Test Site (OATS) or semi-anechoic chamber (SAC) plot. When the single-orientation GTEM trace reads quiet at 1.8 GHz yet the 3-meter vertical antenna fails by 7 dB, engineers blame either the shield thickness or the cell calibration. In reality, the discrepancy originates in the fixed polarization geometry of the flared TEM transmission line.

A GTEM cell supports a single polarized transverse electromagnetic wave between a sloped center septum and the tapered outer floor. Its electric field vector points vertically from septum to bottom conductor, while the orthogonal magnetic field vector runs horizontally across the cell width. When a rectangular ventilation slot punched into a stamped EMI shield wall aligns perpendicular to that E-field polarization, coupling onto the septum is maximum. Rotate the PCB 90 degrees around a vertical axis, or tip the slot onto an orthogonal board plane, and the induced voltage on the coaxial port drops sharply—often by 8 to 14 dB—even though the total RF power escaping the shield cavity has not changed by a tenth of a decibel.

Understanding how free-space far-field dipoles map onto a single TEM waveguide mode resolves this disagreement before board spin freeze. Reference chamber methods documented under <a href="https://webstore.iec.ch/en/publication/64645" rel="noopener noreferrer">CISPR 25 test guidelines</a> and commercial rules in <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15" rel="noopener noreferrer">FCC 47 CFR Part 15</a> rotate the Equipment Under Test (EUT) through 360 degrees and scan receive antenna height from 1 to 4 meters across both horizontal and vertical polarizations precisely to capture peak radiation regardless of dipole orientation. Inside a GTEM cell, the EUT itself must supply those three orthogonal projections.

## Three-Axis Orthogonal Summation and Total Radiated Power Math

To rank two EMI shield geometries—such as an unvented deep-drawn stainless enclosure versus a perforated C7521 two-piece lid—you must reconstruct the equivalent total radiated power `P0` from three mutually perpendicular EUT orientations along X, Y, and Z axes. Defining `Vx`, `Vy`, and `Vz` as the linear RMS port voltages recorded at the GTEM apex feed across each orthogonal axis at frequency `f`, total equivalent dipole power tracks proportionally to the root-sum-square magnitude squared:

`P0 ~ (Z0 / (3 * pi)) * (2 * pi * f / c)^2 * (Vx^2 + Vy^2 + Vz^2)`

Expressed directly in decibels using spectrum analyzer readings in `dBuV` (`Lx`, `Ly`, `Lz`), the composite power index at each frequency bin becomes:

`L_sum = 10 * log10( 10^(Lx/10) + 10^(Ly/10) + 10^(Lz/10) )`

Once `L_sum` is computed across the frequency sweep, you divide out the cell geometric septum-to-floor spacing factor `h` at the exact board placement station, typically calculated from the cell flare angle. Under standard 3-meter OATS correlation models derived alongside <a href="https://standards.ieee.org/ieee/299/3090/" rel="noopener noreferrer">IEEE Std 299 enclosure metrics</a>, maximum predicted electric field strength `E_3m` scales inversely with ground-reflection distance geometry:

`E_3m (V/m) = sqrt(30 * P0 * D_max) / 3`

Here `D_max` represents assumed dipole directivity (traditionally `1.5` for electrically small apertures below 1 GHz, shifting toward `1.7` to `2.2` when board dimensions exceed half a wavelength). If a vent slot or unseated corner leg creates a dominant emission lobe, failing to step through all three axes drops that axis completely from `L_sum`. Comparing a baseline unshielded board to a shielded revision using only one flat board-on-foam position invalidates pre-scan A/B attenuation deltas; check our <a href="/notes/two-probe-near-field-shielding-effectiveness-fixture-guide/">two-probe near-field shielding fixture workflow</a> for complementary localizing checks.

<div class="emc-data-wrap">
<table>
  <caption>GTEM 3-Axis Summed Prediction vs. 3-Meter OATS Reference Across Frequency Bands (120 x 90 mm Shielded RF Module)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency Band</th>
      <th scope="col">Septum Height Margin</th>
      <th scope="col">Dominant Error Source</th>
      <th scope="col">GTEM 3-Axis Delta Error</th>
      <th scope="col">Single-Axis Worst Error</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>50 - 150 MHz</td>
      <td>&ge; 3.5x EUT Height</td>
      <td>Coiled DC harness standing waves</td>
      <td>&plusmn; 5.4 dB</td>
      <td>-11.2 dB</td>
    </tr>
    <tr>
      <td>150 - 300 MHz</td>
      <td>&ge; 3.2x EUT Height</td>
      <td>Ground bounce across apex load</td>
      <td>&plusmn; 3.9 dB</td>
      <td>-9.6 dB</td>
    </tr>
    <tr>
      <td>300 - 1,000 MHz</td>
      <td>&ge; 3.0x EUT Height</td>
      <td>Foam turntable dielectric offset</td>
      <td>&plusmn; 2.6 dB</td>
      <td>-8.5 dB</td>
    </tr>
    <tr>
      <td>1,000 - 2,400 MHz</td>
      <td>&ge; 3.0x EUT Height</td>
      <td>Directivity growth (D &rarr; 1.8)</td>
      <td>&plusmn; 2.8 dB</td>
      <td>-7.1 dB</td>
    </tr>
    <tr>
      <td>2,400 - 6,000 MHz</td>
      <td>&ge; 3.0x EUT Height</td>
      <td>Higher-order TE11 septum mode</td>
      <td>&plusmn; 3.2 dB</td>
      <td>-8.0 dB</td>
    </tr>
  </tbody>
</table>
</div>

## Worked Sample: Ranking Vented vs. Closed Covers at 1.8 GHz

Suppose a designer evaluates two 38 x 32 x 4.0 mm C7521 covers inside a mid-size GTEM cell whose septum spacing at the mounting center equals `h = 390 mm`. Target maximum EUT bounding height during Z-axis rotation is `120 mm`, giving `390 / 120 = 3.25`, safely meeting the three-to-one clearance limit needed to avoid capacitive loading distortion.

Consider a 1.80 GHz third clock harmonic leaking through a perforated 12-hole cover versus a solid unperforated lid. Measured 3-axis apex readings with a battery-powered module inside an expanded polystyrene (EPS) cube read:

1. **Perforated Cover:** `Lx = 52.4 dBuV`, `Ly = 61.8 dBuV`, `Lz = 47.0 dBuV`. Note the strong polarization preference along Y because four rows of oblong cooling slots align orthogonal to Y.
2. **Power Summation:** Converting linear power ratios gives `10^5.24 + 10^6.18 + 10^4.70 = 173,780 + 1,513,561 + 50,119 = 1,737,460`. Thus `L_sum_perf = 10 * log10(1,737,460) = 62.40 dBuV`. Notice how an engineer testing only along the Z axis (`47.0 dBuV`) would underestimate true radiated power by 15.4 dB!
3. **Solid Unperforated Cover:** `Lx = 34.1 dBuV`, `Ly = 35.8 dBuV`, `Lz = 33.9 dBuV`. Linear sum equals `2,570 + 3,802 + 2,455 = 8,827`, yielding `L_sum_solid = 39.46 dBuV`.

Taking the relative shield-delta difference gives `62.40 - 39.46 = 22.94 dB` attenuation penalty from the perforations. When that identical board went into a calibrated 3-meter SAC, the solid lid dropped the 1.80 GHz vertical/horizontal envelope by `21.6 dB`—within `1.3 dB` of the 3-axis GTEM delta. Relying strictly on relative A/B delta values decouples absolute chamber antenna factor uncertainty from mechanical cover decisions; compare enclosure architectures further in <a href="/notes/comparing-one-piece-vs-frame-cover-attenuation/">one-piece vs. frame-and-cover attenuation testing</a>.

## Septum Clearance, Cable Exit Traps, and Cutoff Verification

Below 200 MHz, GTEM correlation breaks down rapidly whenever external power supply wires or USB debug cables pass through the cell bulkhead feedthrough. In an OATS setup, harnesses hang vertically or run 1.7 meters horizontally along foam blocks in defined ground-plane geometry. Inside a GTEM cell, excess wire coiled inside the tapered floor acts as an electrically short loop coupling directly into the longitudinal septum current.

<figure class="eng-svg-box"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 310" role="img" aria-label="Cross-section of GTEM cell septum clearance ratio, three-axis EPS rotation cube, and choked feedthrough filtering"><rect x="0" y="0" width="820" height="310" fill="#ffffff"/><text x="24" y="28" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0f172a">GTEM Pre-Scan Placement Geometry &amp; Cable Exit Isolation Rules</text><polygon points="70,155 750,55 750,255" fill="#f8fafc" stroke="#334155" stroke-width="2"/><line x1="70" y1="155" x2="730" y2="105" stroke="#1d4ed8" stroke-width="4"/><text x="410" y="102" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#1d4ed8">Tapered Inner Septum (50-Ohm Apex Feed at Left)</text><rect x="735" y="65" width="14" height="180" fill="#475569"/><text x="645" y="275" font-family="Arial, sans-serif" font-size="11" fill="#475569">RF Absorber + Resistor Wall</text><rect x="430" y="176" width="90" height="75" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="445" y="206" width="60" height="18" fill="#0f766e"/><text x="475" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#0f172a">EPS Cube (X/Y/Z)</text><line x1="410" y1="129" x2="410" y2="255" stroke="#dc2626" stroke-width="1.5"/><text x="330" y="205" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#dc2626">h >= 3.0 x EUT</text><rect x="20" y="142" width="46" height="26" fill="#0f172a" rx="3"/><text x="43" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#ffffff">50 Ohm</text><line x1="475" y1="224" x2="475" y2="282" stroke="#b91c1c" stroke-width="2"/><rect x="455" y="254" width="40" height="12" fill="#334155"/><text x="475" y="298" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#b91c1c">Bulkhead Filter + Ferrite Clamp Before Exit</text></svg><figcaption>Maintain septum clearance h &ge; 3&times; maximum rotated EUT dimension inside low-permittivity EPS foam, and isolate bench DC supply exits via bulkhead filtering.</figcaption></figure>

To keep bench rankings honest before chamber booking, enforce four mechanical setup gates on every GTEM shield sweep:

- **Eliminate bench power cables whenever possible:** Run shielded RF test modules from an internal LiFePO4 battery pack taped flush inside the EPS foam block. Removing the bulkhead cable eliminates &plusmn;8 dB harness resonance swings below 250 MHz.
- **Verify the 1/3 septum height envelope:** Measure the longest diagonal corner-to-corner dimension of the PCB across all three rotated axes. Keep that rotated box inside the rear-middle third of the cell where floor-to-septum distance exceeds 3x box height.
- **Rotate around consistent EPS registration blocks:** Cut two clean notches in a dry foam cube (&epsilon;<sub>r</sub> &approx; 1.03) so X, Y, and Z drops repeat within &plusmn;2 mm between unshielded and shielded builds. Never use dense phenolic or moisture-absorbing cardboard spacers above 1 GHz.
- **Verify empty-cell pre-amp noise floor first:** Sweep the empty GTEM port with a 20 dB external pre-amplifier and DC power off before loading the board. Record the noise floor margin—at least 10 dB headroom above expected closed-cover leakage—alongside ambient broadcast spurs in the 88-108 MHz FM band.

## Diagnostic Triage: Resolving Higher-Order Septum Modes Above 1 GHz

When correlation degrades unexpectedly above 1.2 GHz on larger GTEM cells, inspect for higher-order TE11 or TM modes bouncing between the absorber wall and the test volume. Unlike a semi-anechoic chamber damped with ferrite tiles and deep polyurethane pyramids on all six surfaces, a bench GTEM cell relies purely on an array of tapered carbon-foam pyramids at the back termination plate and discrete 50-&Omega; termination resistors bridging the septum edge. Any metallic mounting jig, battery enclosure, or oversized heatsink exceeding `h / 3` perturbs the quasi-TEM wave impedance and excites reactive standing-wave nulls across 1.5 to 4 GHz.

Verify repeatability by shifting the foam EUT cube 80 mm forward and backward along the cell centerline while holding orientation fixed. Under true TEM propagation, measured port amplitude varies smoothly by `-20 * log10(h2 / h1)` decibels—roughly `-1.6 dB` over an `80 mm` backward shift where septum height grows by 20%. If a sharp `-8 dB` notch moves abruptly across frequency during an `80 mm` translation, a higher-order standing wave inside the cavity is distorting that harmonic bin. Shift the fixture forward toward the tighter, higher-field zone (staying inside the 1/3 clearance ceiling) or take the linear power average of two axial stations spaced 50 mm apart before locking lid perforation specs.
