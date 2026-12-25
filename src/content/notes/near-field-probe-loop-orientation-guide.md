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
    url: "https://webstore.iec.ch/en/publication/6193"
  - code: "CISPR 25 Ed. 5"
    title: "Vehicles, boats and internal combustion engines — Radio disturbance characteristics"
    publisher: "IEC / CISPR"
    url: "https://webstore.iec.ch/en/publication/64645"
  - code: "IEEE Std 299"
    title: "IEEE Standard Method for Measuring the Effectiveness of Electromagnetic Shielding Enclosures"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/3090/"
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

Swiping an uncalibrated loop randomly over a stamped metal shield creates false peaks that waste hours before accredited chamber time. Magnetic flux from a discrete PCB loop falls as $1/r^{3}$ in the near field, so a 0.5 mm height tremor at 2 mm standoff swings amplitude by roughly 30 percent. Angular drift costs more. A 15° azimuth error on a slot-coupled loop cuts flux linkage by $\cos 15° = 0.966$, and a 45° error drops it to 0.707 — a 3 dB phantom shift that mimics a real seam defect.

Consistent loop orientation turns bench probing into a repeatable delta tool under [IEC 61967-6 near-field probe methodology](https://webstore.iec.ch/en/publication/6193). Separating inductive seam radiation from capacitive E-field hot spots confirms whether a solder skip, corner relief slot, or ungrounded divider fence leaked energy. The playbook below fixes geometry first, then kills the common-mode artifacts that corrupt every reading above 100 MHz.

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

A matched [emc near field probe set](https://www.rohde-schwarz.com/us/products/test-and-measurement/essentials-test-equipment/rs-essentials-digital-oscilloscopes/how-to-choose-a-near-field-probe_256877.html) covers all four rows. Swapping tips mid-sweep without re-zeroing standoff invalidates the delta. Pick the tip before you touch the board.

## How Does H-Loop Azimuth Reveal True Shield Perimeter Seam Leaks?

### Aligning the Loop Window Perpendicular to Flux Rings

Currents flowing along a PCB perimeter rail generate concentric magnetic rings wrapping radially around the metal edge. Whenever an aperture or missing ground via forces current to detour upward across a shield corner slot, localized flux leaks outward perpendicularly across the gap.

Rotate your small 5 mm loop slowly while hovering 2 mm above the perimeter corner until the spectrum peak reaches a sharp null, then turn exactly 90 degrees. That orthogonal direction maximizes flux linkage across the defect axis without confusing broad plane currents. The physics is a dot product: induced EMF scales as $\Phi_B = B \cdot A \cos\theta$, so the null marks $\theta = 90°$ and the peak marks $\theta = 0°$. Log both angles on the fixture drawing. As detailed in [near-field magnetic loop diagnostics](https://interferencetechnology.com/what-you-see-with-near-field-probes/), the null-then-quarter-turn method removes operator bias from the azimuth choice.

### Checking Two-Piece Snap-Lid Contact Spacing

Along snap-fit shield frames, slide the loop edge cleanly along the rim between neighboring dimple detents. Compare signal rise against solid drawn areas on the same board using our [skin depth and aperture cutoff calculator](/calculator/) to tell genuine half-wave slots from minor baseline noise. A 12 mm slot in a 0.2 mm steel lid resonates near $f = c/2L = 12.5$ GHz — far above the 30 MHz–1 GHz band of interest. A 150 mm perimeter gap resonates near 1 GHz. If your peak sits at 450 MHz, the effective slot is roughly 330 mm of detour path, not a single dimple.

<figure class="emc-fig">
  <img src="/charts/near-field-coax-choke-scan-macro.webp" alt="Miniature shielded near-field probe tip with ferrite bead collars angled along a metal shield corner gap" width="1280" height="720" loading="lazy" decoding="async" />
  <figcaption>Ferrite bead chokes fitted along the coaxial feed isolate localized shield seam flux from bench ground-loop pickup.</figcaption>
</figure>

## Suppressing Coaxial Common-Mode Pickup Errors

Bare braided probe jumpers turn into receiving antennas above 100 MHz whenever high-slew switch nodes sit nearby. If moving your hand along the coax tail alters harmonic amplitudes by more than 2 dB on your screen, common-mode cable currents dominate the reading. Treat that 2 dB hand-wave test as a rejection limit: above it, the trace is cable artifact, not seam flux.

Install three cascaded clamp-on ferrite sleeves rated for VHF/UHF impedance directly behind the probe SMA barrel. Each sleeve adds series common-mode impedance $Z_{cm} = j\omega L_{cm}$; three stacked beads at 200 MHz typically deliver 300–500 Ω, enough to break the shield-braid return path. Adding a compact 10 dB inline coaxial attenuator at the spectrum analyzer port further stabilizes impedance matching and keeps sensitive front-end mixers linear during [buck converter pre-compliance scans](/notes/cispr-25-class-5-near-field-probe-buck-converter/). The attenuator also drops the analyzer's own common-mode pickup by 10 dB while costing only 10 dB of sensitivity you can recover with a preamp.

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

Sometimes H-loop seam scans stay quiet yet 3 m radiated chamber measurements still spike near 450 MHz or 1.2 GHz. That mismatch often happens when an ungrounded metal cover picks up high dv/dt electric fields from an inductor top or buck switch node underneath. Capacitive coupling scales as $I = C \, dV/dt$; a 20 pF lid-to-inductor capacitance with a 40 V/ns switch edge injects 0.8 A of displacement current into the cover, which then radiates from every unbonded edge.

Hold a shielded monopole E-field stub vertically above the shield lid center before probing perimeter feet. High reading on the solid lid ceiling coupled with steep drop once touching a grounded tweezers jumper proves floating lid capacitance rather than a slotted perimeter weld under [IEEE Std 299](https://standards.ieee.org/ieee/299/3090/) coupling principles. A 6 dB drop on jumper contact is the pass/fail line. Below 6 dB, the lid bond is adequate and the leak lives elsewhere.

### Isolating Bench Ground-Loop Artifacts From Real Seam Flux?

Yes — and the test takes ninety seconds. Disconnect the probe from the board entirely and lay it on the bench at the same height. Any peak that survives is bench pickup. Next, clamp a ferrite on the analyzer mains cord and repeat. If the peak drops more than 3 dB, your "seam leak" was a ground-loop artifact circulating through the instrument chassis.

A second check: rotate the H-loop 180° in place. Real seam flux keeps the same polarity and amplitude; a cable-borne common-mode signal often flips phase or shifts amplitude by more than 1.5 dB because the loop's own shield geometry changes relative to the cable. Log both readings. Phase flip means cable artifact. Steady amplitude means genuine aperture.

## Three-Step Repeatability Protocol Before Shield Modification

1. **Lock mechanical Z-height with non-conductive tape or foam bumpers:** Tape a 2.0 mm Kapton standoff collar around the plastic loop shroud so every pre-fix and post-fix trace stays at identical radial distance. Verify with a depth gauge; ±0.2 mm tolerance holds amplitude repeatability inside 1 dB at 2 mm standoff.
2. **Capture a bare-board unshielded reference sweep at max-hold:** Log peak frequencies with RBW set near 100 kHz under [CISPR 25](https://webstore.iec.ch/en/publication/64645) band spans before soldering the frame or pressing the cover. Record azimuth angle and standoff beside each peak. A peak without those two numbers is not a data point.
3. **Subtract residual noise floor before estimating shield dB delta:** Never claim 30 dB enclosure shielding where post-shield readings hit analyzer thermal noise floor; insert a 20 dB low-noise preamplifier or test higher-level continuous-wave excitation instead. The analyzer noise floor at 100 kHz RBW sits near −110 dBm; a −108 dBm reading proves nothing about the shield.

For transient high-frequency return currents coupled through split chassis seams, pair magnetic sniffer scans with our [IEC 61000-4-2 ESD ground return analysis](/notes/iec-61000-4-2-esd-ground-return-path-pcb-latchup-mitigation/). The same azimuth discipline applies: fix the loop angle, choke the coax, and only then trust the delta.
