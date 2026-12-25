---
title: "Two-Probe Near-Field Shielding Effectiveness Bench Fixture Guide"
seoTitle: "Two-Probe Shielding Effectiveness Bench Fixture Method"
description: "Configure a repeatable two-probe VNA bench fixture to measure 30 MHz to 3 GHz board-level shield insertion loss, dynamic range, and lid seam leaks."
pubDate: 2027-01-09T10:43:00Z
updatedDate: 2027-01-09T10:43:00Z
authorId: "shielding-physics-desk"
category: "Shielding Physics"
standardRef: "IEEE Std 299.1-2013"
takeaway: "Relative two-probe S21 transmission measurements isolate seam and aperture deltas across board-level shield cans from 30 MHz to 3 GHz using only a VNA and matched 12 mm H-loops. Controlling coax ferrite choking preserves 65 dB dynamic range at 900 MHz, exposing two-piece snap-lid resonance drops past 1 GHz."
chartImage: "/charts/two-probe-near-field-shielding-effectiveness-fixture-guide.webp"
ogImage: "/charts/two-probe-near-field-shielding-effectiveness-fixture-guide-og.jpg"
chartAlt: "Line chart plotting open-fixture dynamic range against soldered C7521 one-piece shield and snap-fit lid attenuation from 30 MHz to 3 GHz"
figcaption: "Two-probe S21 transmission attenuation comparing a continuous-soldered 0.20 mm C7521 cover against a snap-fit lid with 8 mm dimple detents, bounded by system coaxial leakage floor."
related:
  - "near-field-probe-loop-orientation-guide"
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
faqs:
  - q: "Does a two-probe bench test replace a formal IEEE 299.1 shielded enclosure chamber sweep?"
    a: "No; IEEE 299.1 requires calibrated far-field or mode-stirred reverberation excitation for enclosures between 0.1 m and 2 m. A two-probe VNA fixture delivers repeatable relative attenuation deltas between lid revisions on a single PCB footprint."
  - q: "Why does the measured attenuation curve flatten above 1.8 GHz when testing a solid copper foil?"
    a: "Direct RF leakage between coaxial cable shields, SMA adapters, and port VNA grounding bypasses the shield cavity once S21 falls near the fixture noise floor."
  - q: "Should the transmitting TX loop sit inside the shield cavity or outside?"
    a: "Embed a fixed 5 mm TX loop or microstrip launch directly inside the shielded PCB zone soldered to an underside SMA edge connector, and scan the movable RX loop at fixed 2.0 mm height above the lid seam."
citations:
  - code: "IEEE Std 299.1-2013"
    title: "IEEE Standard Method for Measuring the Shielding Effectiveness of Enclosures and Boxes Having All Dimensions between 0.1 m and 2 m"
    publisher: "IEEE Standards Association"
    url: "https://standards.ieee.org/ieee/299.1/4061/"
  - code: "Interference Tech Two-Probe SE"
    title: "Measuring Shielding Effectiveness with Two Near-Field Probes"
    publisher: "Interference Technology"
    url: "https://interferencetechnology.com/measuring-shielding-effectiveness-with-two-near-field-probes/"
  - code: "R&S EMI Debugging"
    title: "EMI Debugging and Analysis — Repeatable Near-Field Localization Methods"
    publisher: "Rohde & Schwarz"
    url: "https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-debugging-and-analysis/emi-debugging_253442.html"
---

<p>Booking an accredited reverberation chamber solely to compare three snap-lid dimple spacings or two nickel-silver frame finishes stalls hardware schedules for weeks. Building a dedicated two-probe transmission fixture turns a two-port vector network analyzer into a fast comparative shielding benchmark right on an engineering lab bench.</p>

<p>Following <a href="https://interferencetechnology.com/measuring-shielding-effectiveness-with-two-near-field-probes/" rel="noopener noreferrer">two-near-field-probe shielding effectiveness methodology</a>, Port 1 drives a stationary magnetic transmit loop (or microstrip resonator) fixed inside the PCB footprint while Port 2 sniffs exterior magnetic leakage through an identical calibrated receive loop. Subtracting shielded S21 transmission from an open-frame unshielded reference sweep yields relative insertion loss without active powered silicon.</p>

## Why Open-Fixture Baseline Calibration Governs Accuracy

Raw S21 numbers captured with a 0.20 mm shield cover snapped in place mean nothing unless bounded by both the bare unshielded reference level and the shorted noise floor. When <a href="https://standards.ieee.org/ieee/299.1/4061/" rel="noopener noreferrer">IEEE Std 299.1-2013 small-enclosure principles</a> scale down below 50 mm PCB footprints, stray coax coupling limits usable dynamic range sharply.

Before soldering any test frame onto the reference coupon, place a solid 0.5 mm double-sided copper laminate sheet over the TX loop bonded continuously along its entire perimeter with copper tape and low-temperature solder. Measure Port 1 to Port 2 transmission across 30 MHz to 3 GHz; any trace rising above minus 75 dB represents instrument and coax shield leakage rather than metal penetration.

The physics behind that floor is worth stating explicitly. At 900 MHz the skin depth in copper is 2.2 µm, so a 0.5 mm sheet is 227 skin depths thick — the metal itself contributes roughly 1,970 dB of attenuation and is effectively a perfect wall. Whatever you measure through it is bypass, not penetration. At 30 MHz skin depth climbs to 12 µm, still 42 skin depths, so the reference sheet stays opaque across the whole sweep. If your floor rises at the low end instead of the high end, the culprit is usually common-mode current on the coax braid driven by the TX loop's near field, not the sheet.

<div class="emc-data-wrap">
<table>
  <caption>Two-Probe Bench Fixture Dynamic Range &amp; Shield Insertion Loss Summary (TX Drive: +10 dBm, IFBW: 1 kHz)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency</th>
      <th scope="col">Unshielded S21 (Ref)</th>
      <th scope="col">Copper Sheet Leakage Floor</th>
      <th scope="col">Available Dynamic Range</th>
      <th scope="col">One-Piece Soldered SE</th>
      <th scope="col">Snap Lid (8 mm Dimples)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>100 MHz</td>
      <td>-18.4 dB</td>
      <td>-90.4 dB</td>
      <td>72.0 dB</td>
      <td>48.2 dB</td>
      <td>43.0 dB</td>
    </tr>
    <tr>
      <td>500 MHz</td>
      <td>-11.2 dB</td>
      <td>-78.2 dB</td>
      <td>67.0 dB</td>
      <td>53.0 dB</td>
      <td>42.6 dB</td>
    </tr>
    <tr>
      <td>900 MHz</td>
      <td>-9.8 dB</td>
      <td>-75.0 dB</td>
      <td>65.2 dB</td>
      <td>52.4 dB</td>
      <td>36.4 dB</td>
    </tr>
    <tr>
      <td>1,500 MHz</td>
      <td>-12.5 dB</td>
      <td>-74.5 dB</td>
      <td>62.0 dB</td>
      <td>48.1 dB</td>
      <td>28.5 dB</td>
    </tr>
    <tr>
      <td>2,400 MHz</td>
      <td>-14.8 dB</td>
      <td>-72.3 dB</td>
      <td>57.5 dB</td>
      <td>41.2 dB</td>
      <td>19.2 dB</td>
    </tr>
    <tr>
      <td>3,000 MHz</td>
      <td>-16.1 dB</td>
      <td>-70.1 dB</td>
      <td>54.0 dB</td>
      <td>37.8 dB</td>
      <td>14.8 dB</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full dynamic range columns.</p>

## Coaxial Choking and Double-Shielded Cable Routing

Most home-built two-probe rigs hit an artificial 35 dB ceiling not because the stamped shield leaks, but because RF current runs outside the RX coaxial braid straight across the bench. Always use phase-stable semi-rigid or double-braided RG-402 jumper cables exiting vertically beneath the test PCB rather than looping sideways past the shield cover.

Stack three Fair-Rite Type 43 snap beads immediately behind the RX probe handle and insert a 6 dB attenuator directly onto VNA Port 2 to suppress standing-wave ripple along long coax spans. Narrowing analyzer IF bandwidth from 10 kHz down to 1 kHz buys an immediate 10 dB noise floor bonus without adding preamplifiers.

Keep physical coupling geometry rigidly repeatable via <a href="https://www.rohde-schwarz.com/us/solutions/electronics-testing/emc-testing/emi-debugging-and-analysis/emi-debugging_253442.html" rel="noopener noreferrer">Rohde &amp; Schwarz near-field localization discipline</a>: fix the external RX loop in a non-conductive Delrin or Kapton micrometer cradle 2.0 mm above the lid centerline, then index linearly along perimeter dimples to catch slot-mode dips.

Probe height is the single largest source of run-to-run scatter. Magnetic near-field coupling from a 12 mm H-loop falls roughly as 1/r³ in the reactive zone, so lifting the RX loop from 2.0 mm to 3.0 mm costs about 7 dB of apparent attenuation at 100 MHz — enough to fake a lid improvement. Lock the cradle with a 0.05 mm shim gauge and reject any run where the open-frame reference at 100 MHz drifts more than ±0.5 dB from the stored baseline. Loop orientation matters equally: a 90° rotation about the loop axis flips the null plane and can read 20 dB low on a seam that is actually leaking.

## Interpreting Snap-Lid Dimple Cutoff Dips vs Seam Resonance

Looking closely at the measured sweep curves, a continuous soldered 0.20 mm C7521 enclosure tracks within 15 dB of fixture noise ceiling up to 900 MHz before gradually sloping down as corner relief fillets become electrically significant. In contrast, the two-piece snap lid retaining dimples every 8 mm plunges sharply past 1.5 GHz.

At 2.4 GHz, an 8 mm unsupported gap represents roughly lambda over sixteen in air and approaches quarter-wave excitation inside the edge seam when adjacent traces add stray capacitance. Tightening perimeter retention dimples from 8 mm down to 4 mm recovers 14 dB to 18 dB of insertion loss across ISM Wi-Fi bands without changing sheet alloy thickness.

The dimple contact itself is a mechanical problem before it is an RF problem. A typical snap detent on 0.20 mm C7521 deflects 0.35 mm to 0.50 mm during engagement, and if the frame land is stamped flat to ±0.03 mm while the lid skirt carries a 0.08 mm bow, contact pressure varies around the perimeter. Where pressure drops, the tin-iron intermetallic layer (FeSn2, typically 0.3 µm to 1.0 µm on tinplate) oxidizes and contact resistance climbs from milliohms to tens of ohms — a seam that measured 40 dB on the first engagement can read 22 dB after twenty mating cycles. Specify a minimum 0.15 N per dimple normal force and verify with a push-pull gauge on the first article, not on the production line.

## How Do You Keep a Reference Coupon Repeatable Across Shield Revisions?

Etch a four-layer FR4 coupon board featuring an underside launch SMA pad driving a single grounded 10 mm semicircular loop centered inside a 25 mm by 25 mm universal shield perimeter ring. Drill dense 0.35 mm via stitching every 2.0 mm around the solder footprint so substrate cavity radiation never masks cover leakage.

Solder the test fence onto the coupon once, run an open-frame baseline sweep first, and then press candidate snap covers, elastomeric strips, or perforated ventilated lids sequentially without touching TX drive amplitude. Logging repeatable delta sweeps lets teams verify fixture shielding fixes in under fifteen minutes before committing active silicon to a formal pre-scan.

Two failure modes kill coupon repeatability. First, a single cold solder joint on the fence perimeter creates a 0.1 mm gap that reads as 30 dB of "shield attenuation" at 2 GHz — inspect the fillet under 10× magnification and reject any joint with visible voiding. Second, reflowing the SMA launch more than twice lifts the center pin and shifts the open-frame reference by 3 dB to 5 dB, so dedicate one coupon per shield revision rather than reworking a single board.

When interpreting snap-fit seam leakage above 2 GHz, compare measured delta curves with our <a href="/comparing-one-piece-vs-frame-cover-attenuation/">one-piece vs. two-piece shield attenuation study</a>.</p>
