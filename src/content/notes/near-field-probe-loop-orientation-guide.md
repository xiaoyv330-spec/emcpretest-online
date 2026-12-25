---
title: "Near-Field H & E Probe Orientation at EMI Shield Can Seams"
seoTitle: "Near-Field Probe Loop Orientation Guide | EMC Pretest"
description: "Pinpoint EMI shield can seam leaks with H-field and E-field near-field probe angles, ferrite cable chokes, and repeatability controls."
pubDate: 2026-12-24T08:00:00Z
updatedDate: 2026-12-25T09:24:00Z
authorId: "rf-bench-desk"
category: "Near-Field Diagnostics"
standardRef: "CISPR 25 / IEC 61967-6"
customPath: "/near-field-probe-loop-orientation-guide/"
takeaway: "Maximum H-field pickup occurs only when magnetic flux passes perpendicularly through the probe loop face. Sweeping seam slots with the loop edge aligned parallel to the solder joint captures transverse magnetic leakage cleanly, provided coax common-mode chokes suppress cable shield pickup."
chartImage: "/charts/near-field-loop-probe-seam-bench.webp"
ogImage: "/charts/near-field-loop-probe-seam-bench-og.jpg"
chartAlt: "Dark laboratory bench photograph showing a circular magnetic near-field loop probe positioned beside an EMI shield can solder seam"
figcaption: "Circular H-field loop oriented edge-on along a soldered perimeter shield seam while keeping tip standoff distance constant."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
faqs:
  - q: "Should the flat face of an H-field loop probe lie parallel or perpendicular to a shield seam?"
    a: "Keep the loop plane orthogonal to the PCB surface and aligned parallel along the seam edge so magnetic field lines encircling seam currents thread directly through the loop opening."
  - q: "Why does touching the coaxial cable shift near-field spectrum peaks by 6 to 10 dB?"
    a: "Without split-ferrite chokes near the probe SMA barrel, the braided outer shield acts as a stray dipole receiving ambient bench switching noise."
  - q: "When should an E-field stub probe replace an H-field loop around a shield cover?"
    a: "Switch to a monopole E-field probe above high-impedance voltage nodes, ungrounded floating metal lids, or plastic enclosure openings above 800 MHz."
  - q: "How close should the loop tip be held during before-and-after shield delta checks?"
    a: "Fix standoff distance with a 2 mm to 4 mm Kapton or foam spacer so inverse-cube near-field amplitude roll-off does not mask real attenuation."
citations:
  - code: "IEC 61967-6"
    title: "Integrated Circuits — Measurement of Electromagnetic Emissions, 150 kHz to 1 GHz — Magnetic Probe Method"
    publisher: "IEC"
    url: "https://webstore.iec.ch/publication/6204"
  - code: "CISPR 25 Ed. 5"
    title: "Vehicles, boats and internal combustion engines — Radio disturbance characteristics"
    publisher: "IEC / CISPR"
    url: "https://webstore.iec.ch/publication/5976"
  - code: "IEEE Std 299"
    title: "IEEE Standard Method for Measuring the Effectiveness of Electromagnetic Shielding Enclosures"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/4409/"
  - code: "47 CFR 15B"
    title: "FCC Part 15 Subpart B Unintentional Radiators"
    publisher: "eCFR"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "R&S Probe Selection"
    title: "How to Choose a Near Field Probe — Loop Bandwidth and Coupling Geometry"
    publisher: "Rohde & Schwarz"
    url: "https://www.rohde-schwarz.com/us/products/test-and-measurement/essentials-test-equipment/rs-essentials-digital-oscilloscopes/how-to-choose-a-near-field-probe_256877.html"
  - code: "Interference Tech Loop Diagnostics"
    title: "What You See With Near-Field Probes — Spatial Resolution vs Magnetic Flux Alignment"
    publisher: "Interference Technology"
    url: "https://interferencetechnology.com/what-you-see-with-near-field-probes/"
---

<p>Swiping an uncalibrated loop randomly over a stamped metal shield creates false peaks that waste hours before accredited chamber time. Because magnetic flux drops roughly as distance cubed near discrete PCB loops, angular drift and height tremor swing spectrum traces more than the actual seam defect.</p>

<p>Consistent loop orientation turns bench probing into a repeatable delta tool under <a href="https://webstore.iec.ch/publication/6204" rel="noopener noreferrer">IEC 61967-6 near-field probe methodology</a>. Separating inductive seam radiation from capacitive E-field hot spots confirms whether a solder skip, corner relief slot, or ungrounded divider fence leaked energy.</p>

## Magnetic Loop vs Electric Tip Probe Geometry Matrix

<div class="emc-data-wrap">
<table>
  <caption>Near-Field Probe Orientation, Target Defect Signature, and Valid Standoff Band</caption>
  <thead>
    <tr>
      <th scope="col">Probe Tip Type</th>
      <th scope="col">Physical Orientation to Seam</th>
      <th scope="col">Primary Field Coupled</th>
      <th scope="col">Fault Signature Pinpointed</th>
      <th scope="col">Recommended Band &amp; Height</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Large Loop (10–20 mm)</td>
      <td>Loop face vertical, axis along trace</td>
      <td>Magnetic (H-field)</td>
      <td>Wide area ground-loop bounce, bulk chassis current</td>
      <td>150 kHz – 150 MHz @ 5 mm</td>
    </tr>
    <tr>
      <td>Small Loop (3–6 mm)</td>
      <td>Loop edge parallel to shield solder foot</td>
      <td>Magnetic (H-field)</td>
      <td>Cold solder skips, open corner tabs, divider gaps</td>
      <td>30 MHz – 3.0 GHz @ 2 mm</td>
    </tr>
    <tr>
      <td>Micro Loop (1–2 mm)</td>
      <td>Orthogonal 90° rotation over dimples</td>
      <td>Localized H-field</td>
      <td>Individual snap-lid retention dimple spacing</td>
      <td>500 MHz – 6.0 GHz @ 1–2 mm</td>
    </tr>
    <tr>
      <td>Shielded E-Field Stub</td>
      <td>Tip normal (90°) to lid surface</td>
      <td>Electric (E-field)</td>
      <td>Floating cover resonance, high-dv/dt node</td>
      <td>100 MHz – 6.0 GHz @ 2–3 mm</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full orientation columns.</p>

## How Does H-Loop Azimuth Reveal True Shield Perimeter Seam Leaks?

### Aligning the Loop Window Perpendicular to Flux Rings

Currents flowing along a PCB perimeter rail generate concentric magnetic rings wrapping radially around the metal edge. Whenever an aperture or missing ground via forces current to detour upward across a shield corner slot, localized flux leaks outward perpendicularly across the gap.

Rotate your small 5 mm loop slowly while hovering 2 mm above the perimeter corner until the spectrum peak reaches a sharp null, then turn exactly 90 degrees. As detailed in <a href="https://interferencetechnology.com/what-you-see-with-near-field-probes/" rel="noopener noreferrer">near-field magnetic loop diagnostics</a>, that orthogonal direction maximizes flux linkage across the defect axis without confusing broad plane currents. Match loop diameter and shielded tip geometry carefully using <a href="https://www.rohde-schwarz.com/us/products/test-and-measurement/essentials-test-equipment/rs-essentials-digital-oscilloscopes/how-to-choose-a-near-field-probe_256877.html" rel="noopener noreferrer">Rohde &amp; Schwarz near-field probe selection criteria</a> before swapping tips mid-sweep.

### Checking Two-Piece Snap-Lid Contact Spacing

Along snap-fit shield frames, slide the loop edge cleanly along the rim between neighboring dimple detents. Compare signal rise against solid drawn areas on the same board using our <a href="/calculator/">skin depth and aperture cutoff calculator</a> to tell genuine half-wave slots from minor baseline noise.

<figure class="emc-fig">
  <img src="/charts/near-field-coax-choke-scan-macro.webp" alt="Miniature shielded near-field probe tip with ferrite bead collars angled along a metal shield corner gap" width="1280" height="720" loading="lazy" decoding="async" />
  <figcaption>Ferrite bead chokes fitted along the coaxial feed isolate localized shield seam flux from bench ground-loop pickup.</figcaption>
</figure>

## Suppressing Coaxial Common-Mode Pickup Errors

Bare braided probe jumpers turn into receiving antennas above 100 MHz whenever high-slew switch nodes sit nearby. If moving your hand along the coax tail alters harmonic amplitudes by more than 2 dB on your screen, common-mode cable currents dominate the reading.

Install three cascaded clamp-on ferrite sleeves rated for VHF/UHF impedance directly behind the probe SMA barrel. Adding a compact 10 dB inline coaxial attenuator at the spectrum analyzer port further stabilizes impedance matching and keeps sensitive front-end mixers linear during <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">buck converter pre-compliance scans</a>.

<div class="yt-lite-card" data-yt-id="oWERNOmtdbk" data-yt-title="Understanding Near Field Probes (Rohde &amp; Schwarz Bench Lab)">
  <div class="yt-lite-thumb">
    <img src="https://i.ytimg.com/vi/oWERNOmtdbk/hqdefault.jpg" alt="Video preview: Understanding Near Field Probes by Rohde &amp; Schwarz" width="480" height="360" loading="lazy" decoding="async" />
    <button type="button" class="yt-lite-play" aria-label="Load video: Understanding Near Field Probes">&#9654; Load Lab Video</button>
  </div>
  <div class="yt-lite-meta">
    <span class="yt-lite-kicker">Bench Video Reference &middot; Rohde &amp; Schwarz</span>
    <strong>Understanding Near Field Probes: H-Field Loop Orientation &amp; Standoff Control</strong>
    <small>Click to load privacy-enhanced youtube-nocookie.com player (no autoplay pre-fetch)</small>
  </div>
</div>

## How Do Engineers Separate Floating Cover E-Field Coupling From Seam Leaks?

### Testing Unbonded Two-Piece Lids and Tall Inductors

Sometimes H-loop seam scans stay quiet yet 3 m radiated chamber measurements still spike near 450 MHz or 1.2 GHz. That mismatch often happens when an ungrounded metal cover picks up high dv/dt electric fields from an inductor top or buck switch node underneath.

Hold a shielded monopole E-field stub vertically above the shield lid center before probing perimeter feet. High reading on the solid lid ceiling coupled with steep drop once touching a grounded tweezers jumper proves floating lid capacitance rather than a slotted perimeter weld under <a href="https://standards.ieee.org/ieee/299/4409/" rel="noopener noreferrer">IEEE Std 299</a> coupling principles.

## Three-Step Repeatability Protocol Before Shield Modification

1. **Lock mechanical Z-height with non-conductive tape or foam bumpers:** Tape a 2.0 mm Kapton standoff collar around the plastic loop shroud so every pre-fix and post-fix trace stays at identical radial distance.
2. **Capture a bare-board unshielded reference sweep at max-hold:** Log peak frequencies with RBW set near 100 kHz under <a href="https://webstore.iec.ch/publication/5976" rel="noopener noreferrer">CISPR 25</a> band spans before soldering the frame or pressing the cover.
3. **Subtract residual noise floor before estimating shield dB delta:** Never claim 30 dB enclosure shielding where post-shield readings hit analyzer thermal noise floor; insert a 20 dB low-noise preamplifier or test higher-level continuous-wave excitation instead.

For transient high-frequency return currents coupled through split chassis seams, pair magnetic sniffer scans with our <a href="/notes/iec-61000-4-2-esd-ground-return-path-pcb-latchup-mitigation/">IEC 61000-4-2 ESD ground return analysis</a>.
