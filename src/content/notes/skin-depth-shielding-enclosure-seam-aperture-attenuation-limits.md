---
title: "Skin Depth and Seam Aperture Limits in RF Shielding Enclosures"
seoTitle: "Skin Depth & Seam Aperture Limits in RF Shielding Cans"
description: "Calculating conductor skin depth, absorption loss, and seam slot cutoff limits across 100 MHz to 6 GHz enclosures referencing IEC 61000-4-23."
pubDate: 2026-12-24T01:22:41Z
updatedDate: 2026-12-25T09:38:00Z
authorId: "shielding-physics-desk"
category: "Shielding Physics"
standardRef: "IEC 61000-4-23"
takeaway: "At 1 GHz, copper skin depth shrinks to 2.09 um, pushing theoretical solid-wall absorption far past the practical 120 dB board-level limit. Real enclosure attenuation collapses to 20.0 dB at 1 GHz whenever an un-gasketed 15 mm lid slot exceeds lambda over twenty, proving seams govern real-world performance."
chartImage: "/charts/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits.webp"
ogImage: "/charts/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits-og.jpg"
chartAlt: "Slot aperture shielding ceiling curves from 100 MHz to 5.8 GHz for 5 mm, 15 mm, and 35 mm seam gaps"
figcaption: "Theoretical half-wave aperture shielding ceiling across 100 MHz to 5.8 GHz for 5 mm, 15 mm, and 35 mm enclosure seam lengths, highlighting the 20 dB drop at 1 GHz for 15 mm gaps."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics"
faqs:
  - q: "Why does increasing enclosure wall thickness from 0.5 mm to 2.0 mm rarely improve 2.4 GHz shielding?"
    a: "Above 100 MHz, solid copper or aluminum walls already exceed 100 skin depths, so virtually all leakage escapes through fastener gaps, display cutouts, and ventilation apertures rather than through bulk metal."
  - q: "What is the maximum safe fastener spacing for a 2.4 GHz Wi-Fi module shield?"
    a: "At 2.4 GHz, wavelength is 125 mm, so keeping continuous un-gasketed seam gaps below 6.2 mm (lambda over twenty) preserves at least 20 dB of aperture margin."
citations:
  - code: "IEC 61000-4-23"
    title: "IEC 61000-4-23:2000 — Test Methods for HEMP and Radiated Protective Devices"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/4193"
  - code: "Directive 2014/30/EU"
    title: "EU Electromagnetic Compatibility (EMC) Directive 2014/30/EU"
    publisher: "EUR-Lex"
    url: "https://eur-lex.europa.eu/eli/dir/2014/30/oj"
  - code: "IEEE Std 299.1-2013"
    title: "IEEE Standard Method for Measuring the Shielding Effectiveness of Enclosures and Boxes Having All Dimensions between 0.1 m and 2 m"
    publisher: "IEEE Standards Association"
    url: "https://standards.ieee.org/ieee/299.1/4061/"
  - code: "Interference Tech BLS Apertures"
    title: "Analysis of Shielding Effectiveness for Board-Level Shielding with Multiple Apertures"
    publisher: "Interference Technology"
    url: "https://www.signalintegrityjournal.com/blogs/12-fundamentals/post/1088-far-field-emissions-from-pcb-cavities"
---
## Why Solid Metal Formulas Mislead Enclosure Designers

Engineers frequently select thick aluminum or copper-nickel shield cans expecting 80 dB of attenuation across the entire gigahertz spectrum. Under <a href="https://webstore.iec.ch/en/publication/4193" rel="noopener noreferrer">IEC 61000-4-23 radiated protective device test methods</a>, however, measured shielding effectiveness is dictated almost entirely by discontinuities rather than solid wall physics.

At 1 GHz, the electromagnetic skin depth of annealed copper is just 2.09 um, and even low-conductivity stainless steel exhibits a skin depth near 13.5 um. That means a 0.20 mm solid wall surpasses the 120 dB practical bulk-metal ceiling by a wide margin.

Once real-world enclosures incorporate cover seams, cooling vents, and PCB ground via transitions, slot-antenna leakage bypasses the bulk metal completely. Evaluating skin depth alongside small-enclosure rules defined under <a href="https://standards.ieee.org/ieee/299.1/4061/" rel="noopener noreferrer">IEEE 299.1 shielding effectiveness methodology</a> and <a href="https://www.signalintegrityjournal.com/blogs/12-fundamentals/post/1088-far-field-emissions-from-pcb-cavities" rel="noopener noreferrer">aperture attenuation analysis for board-level shields</a> prevents costly late-stage mechanical redesigns.

## Skin Depth and Wave-Impedance Crossover Math

Skin depth decreases proportionally to one over the square root of frequency, magnetic permeability, and conductivity. Below 100 kHz, non-magnetic aluminum at 0.5 mm thickness allows low-frequency magnetic flux to penetrate because thickness is comparable to a single skin depth.

Near-field behavior also shifts dramatically across distance. Inside the boundary radius of wavelength divided by two pi, wave impedance diverges sharply from 377 ohm: magnetic loops exhibit low impedance and weak reflection loss, whereas high-voltage electric dipoles reflect strongly off conductive surfaces.

Use our interactive <a href="/calculator/">Skin Depth &amp; Near-Field Attenuation Calculator</a> to compute exact skin depth, absorption loss, and wave-impedance transition distance for your enclosure alloy before committing to sheet thickness.

<div class="emc-data-wrap">
<table>
  <caption>Skin Depth, Absorption, and Slot Aperture Ceiling Across Common Shielding Materials (t = 0.20 mm, Slot = 15 mm)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency</th>
      <th scope="col">Cu Skin Depth</th>
      <th scope="col">SUS304 Skin Depth</th>
      <th scope="col">0.20 mm Cu Absorption</th>
      <th scope="col">15 mm Slot Ceiling</th>
      <th scope="col">Limiting Mechanism</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1 MHz</td>
      <td>66.1 um</td>
      <td>422.0 um</td>
      <td>26.3 dB</td>
      <td>60.0 dB</td>
      <td>Bulk metal absorption</td>
    </tr>
    <tr>
      <td>100 MHz</td>
      <td>6.61 um</td>
      <td>42.2 um</td>
      <td>&gt;120 dB (Theory; Seam-Limited)</td>
      <td>40.0 dB</td>
      <td>Seam slot leakage</td>
    </tr>
    <tr>
      <td>1,000 MHz</td>
      <td>2.09 um</td>
      <td>13.3 um</td>
      <td>&gt;120 dB (Theory; Seam-Limited)</td>
      <td>20.0 dB</td>
      <td>Seam slot leakage</td>
    </tr>
    <tr>
      <td>2,400 MHz</td>
      <td>1.35 um</td>
      <td>8.61 um</td>
      <td>&gt;120 dB (Theory; Seam-Limited)</td>
      <td>12.4 dB</td>
      <td>Seam slot resonance</td>
    </tr>
    <tr>
      <td>5,800 MHz</td>
      <td>0.87 um</td>
      <td>5.54 um</td>
      <td>&gt;120 dB (Theory; Seam-Limited)</td>
      <td>4.7 dB</td>
      <td>Half-wave slot breakdown</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>

## Seam Slot Cutoff and Fastener Pitch Design

Any un-bonded seam gap of length L acts as a slot radiator whose attenuation drops to 0 dB when L reaches half a wavelength. In practical designs complying with <a href="https://eur-lex.europa.eu/eli/dir/2014/30/oj" rel="noopener noreferrer">EU EMC Directive 2014/30/EU essential requirements</a>, keep maximum uninterrupted seam length below lambda over twenty.

At 2.4 GHz, lambda over twenty equals 6.25 mm, which explains why a two-piece aluminum enclosure secured with M3 screws every 40 mm fails Wi-Fi coexistence tests. Either tighten dimple contact spacing on stamped shield covers to 5 mm or install a continuous conductive elastomer gasket.

Remember that conductive gaskets require consistent 25 percent to 35 percent compression deflection across every mating span. Over-thinning flanges or placing screws outside the gasket line bows the lid between fasteners and restores the radiating slot.

## How Tight Must Board-Level Shield Can Ground Via Pitch Be?

On multi-layer PCBs, the perimeter solder land of a board-level shield can forms an equivalent seam through the substrate dielectric. Because FR4 has a relative permittivity near 4.2, signal wavelength shrinks by roughly half inside the board.

That dielectric compression halves maximum allowable ground via spacing around the shield footprint. Space stitching vias every 2.5 mm to 3.0 mm along the fence pad if your design suppresses 5 GHz harmonics, and tie internal ground layers directly to every perimeter via.

When shield cans sit over noisy switching nodes, combine tight via stitching with the loop-shrinking layout techniques covered in our <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">CISPR 25 buck converter troubleshooting note</a> and check 3 m harmonic roll-off against <a href="/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/">FCC Part 15B radiated limits</a>.

## Ventilation Waveguides and Mating Surface Finishes

Airflow cutouts larger than 10 mm severely compromise gigahertz attenuation unless converted into honeycomb waveguides below cutoff. A hexagonal cell measuring 3.2 mm wide by 12.7 mm deep sustains greater than 65 dB attenuation below 15 GHz while passing cooling air.

Finally, prohibit insulating paint, powder coat, or sulfuric anodizing along mating flanges. Specify RoHS-compliant trivalent chromate conversion or masked bare aluminum contact pads so contact impedance stays below 2.5 milliohms across thermal cycling.

## Corner Tab Geometry and Drawn vs Folded Cans

Deep-drawn one-piece metal cans eliminate corner seams entirely, preserving high shielding effectiveness past 6 GHz. Folded sheet-metal cans stamped with open corner reliefs leave 1.5 mm to 3.0 mm vertical corner slots that leak gigahertz harmonics directly toward adjacent antennas.

When folded progressive-die cans are required for cost or height constraints, tuck corner relief tabs slightly inward so mating flanges overlap by at least 1.0 mm. Solder all four folded corners at assembly or apply conductive nickel-filled epoxy across vertical corner joints during prototyping.

## Near-Field Magnetic Coupling Inside Small Enclosures

Be cautious when mounting a 0.20 mm non-magnetic shield cover less than 2 mm above a tall power inductor. Intense near-field magnetic flux induces circulating eddy currents inside the cover plate, which can re-radiate energy if the cover lacks dense ground return pins.

Increasing inductor-to-cover clearance from 1.5 mm to 3.5 mm reduces eddy-current heating and cuts low-frequency magnetic coupling by roughly 6 dB. Alternatively, evaluate higher-permeability ferrous covers at sub-10 MHz frequencies where non-magnetic skin depth exceeds cover wall thickness.

## How Should Enclosure Attenuation Be Probed With a Sniffer Loop?

Verify enclosure integrity directly on the bench using a 5 mm magnetic sniffer loop wired to a tracking generator or spectrum analyzer. First map peak amplitudes directly over the unshielded RF IC at a fixed 4 mm probe standoff height.

Next, solder or clip the shield cover onto its PCB perimeter pads and trace the probe slowly along all four seam walls, lid dimples, and vent cutouts. Any localized hot spot exceeding 15 dB above surrounding solid wall readings identifies a cold solder bridge, warped flange, or missing ground via.

## Fastener Torque and Gasket Creep Over Temperature

Mechanical enclosures using conductive silicone-nickel elastomers lose shielding margin over months if flange bolts bottom out without compression stops. Machine recessed groove channels or place metallic crush limiters around M3 screws to hold elastomer deflection precisely at 25 to 30 percent.

Check contact resistance across the lid-to-base seam before and after a 72-hour 85 C thermal bake. Stable milliohm bonding confirms that plastic housing bosses or thin aluminum flanges have not relaxed away from the conductive gasket line.

