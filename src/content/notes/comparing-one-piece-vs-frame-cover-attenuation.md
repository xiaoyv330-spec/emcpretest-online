---
title: "One-Piece vs. Frame-and-Cover Shield Attenuation in Near-Field Scans"
seoTitle: "1-Piece vs 2-Piece Shield Seam Scans | EMC Pretest"
description: "Compare 1 to 6 GHz near-field H-loop seam leakage between soldered one-piece deep-drawn cans and snap-fit two-piece EMI shields."
pubDate: 2027-01-02T11:43:00Z
updatedDate: 2027-01-02T11:43:00Z
authorId: "shielding-physics-desk"
category: "Enclosure Shielding"
standardRef: "IEEE Std 299 / CISPR 25"
customPath: "/comparing-one-piece-vs-frame-cover-attenuation/"
takeaway: "Soldered one-piece deep-drawn cans keep seam leakage down near probe noise floors up through 6 GHz, whereas two-piece frame-and-cover shields rely on perimeter dimples spaced every 4 to 8 mm—leaking cleanly whenever dimple span approaches lambda/20 or oxide raises contact milliohms."
chartImage: "/charts/rf-chamber-cavity-fixture-dark.webp"
ogImage: "/charts/rf-chamber-cavity-fixture-dark-og.jpg"
chartAlt: "Darkened anechoic test chamber fixture comparing a solid one-piece drawn metal shield beside an open two-piece frame and cover"
figcaption: "Anechoic fixture comparing closed continuous-wall one-piece construction against removable snap-fit frame-and-cover hardware."
related:
  - "near-field-probe-loop-orientation-guide"
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
faqs:
  - q: "At what frequency do snap-fit two-piece shield covers diverge visibly from soldered one-piece cans?"
    a: "Divergence appears sharply between 1.5 GHz and 6 GHz, where dimple contact spacing (often 6–10 mm) enters half-wave slot behavior while one-piece walls stay continuous."
  - q: "How many dB of near-field attenuation separates a well-tightened 5 mm dimple lid from a 12 mm dimple lid?"
    a: "Tightening contact dimple pitch from 12 mm down to 4–5 mm consistently cuts localized 2.4–5.8 GHz seam hot spots by 10 to 16 dB in bench H-loop sweeps."
  - q: "Can open corner reliefs on a one-piece folded can leak as badly as a two-piece lid seam?"
    a: "Yes. An oversized 2.5 mm folded corner relief without overlap tabs forms a vertical slot emitter matching poorly clamped two-piece covers past 3 GHz."
  - q: "Why should two-piece cover scans inspect every dimple bay rather than one wall point?"
    a: "Bow along long frame spans opens center dimples while corner clips lock tight; sweeping the H-loop slowly around the full rim exposes localized gap lifts immediately."
citations:
  - code: "IEEE Std 299"
    title: "IEEE Standard Method for Measuring the Effectiveness of Electromagnetic Shielding Enclosures"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/3090/"
  - code: "CISPR 25 Ed. 5"
    title: "Vehicles, boats and internal combustion engines — Radio disturbance characteristics"
    publisher: "IEC / CISPR"
    url: "https://webstore.iec.ch/en/publication/64645"
  - code: "IEC 61967-6"
    title: "Integrated Circuits — Magnetic Probe Measurement Method"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/6193"
  - code: "IEC 61000-4-3"
    title: "Radiated, radio-frequency, electromagnetic field immunity test"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/59849"
---

<p>Selecting between one-piece soldered cans and removable two-piece frame-and-cover assemblies balances rework speed against high-frequency seam integrity. Near-field magnetic loop sweeps across active RF modules show cleanly where continuous metal fillets end and dimple slot physics take over. The two architectures are not separated by material or thickness; they are separated by how much unbonded perimeter length the mechanical design leaves behind.</p>

<p>Under <a href="https://standards.ieee.org/ieee/299/3090/" rel="noopener noreferrer">IEEE Std 299 coupling fundamentals</a>, both architectures perform identically below 800 MHz when perimeter ground vias hold tight; above 1.8 GHz, mechanical contact density governs chamber compliance margin. The reason is geometric. A seam behaves as a slot antenna whose cutoff sits at <code>f<sub>c</sub> = c / (2 &times; L)</code> for a slot of length <code>L</code>. A 10 mm unbonded span between retention dimples has a half-wave resonance at <code>3&times;10<sup>8</sup> / (2 &times; 0.010) = 15 GHz</code> in free space, but the same span loaded by the PCB ground plane and the shield cavity wall pulls the effective resonance down by a factor of 2 to 4, landing energy squarely in the 2.4–5.8 GHz band. That is why sparse dimple pitch fails where intuition says it should not.</p>

<h2>1–6 GHz Seam Architecture Attenuation Matrix</h2>

<div class="emc-data-wrap">
<table>
  <caption>Measured Bench Delta Attenuation by Shield Architecture (2 mm Loop Standoff)</caption>
  <thead>
    <tr>
      <th scope="col">Shield Mechanical Architecture</th>
      <th scope="col">Primary Seam Aperture Path</th>
      <th scope="col">Bench SE @ 800 MHz</th>
      <th scope="col">Bench SE @ 2.4 GHz</th>
      <th scope="col">Bench SE @ 5.8 GHz</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1-Piece Deep-Drawn Solid Can</td>
      <td>PCB solder fillet + corner radii only</td>
      <td>48 – 60 dB</td>
      <td>52 – 64 dB</td>
      <td>46 – 58 dB</td>
    </tr>
    <tr>
      <td>1-Piece Folded Can (1.8 mm Open Relief)</td>
      <td>Vertical corner notch slot</td>
      <td>44 – 55 dB</td>
      <td>36 – 46 dB</td>
      <td>26 – 34 dB (corner leak)</td>
    </tr>
    <tr>
      <td>2-Piece Frame + Lid (4–5 mm Dimple Pitch)</td>
      <td>Dimple bridge gap &lt; &lambda;/20</td>
      <td>45 – 56 dB</td>
      <td>42 – 52 dB</td>
      <td>32 – 42 dB</td>
    </tr>
    <tr>
      <td>2-Piece Frame + Lid (10–12 mm Sparse Clips)</td>
      <td>Long unbonded rim gap slots</td>
      <td>38 – 46 dB</td>
      <td>22 – 32 dB</td>
      <td>12 – 20 dB (slot peak)</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full frequency band sweeps.</p>

<p>Read the last two rows as a mechanical tolerance problem, not a shielding-material problem. A snap-lid cover stamped from 0.20 mm C7521 nickel silver with a nominal 0.15 mm interference at each dimple loses that interference the moment the frame flange bows. A 40 mm long frame span with 0.08 mm of bow lifts the center dimples completely off the mating land, converting a 5 mm pitch into an effective 20 mm aperture. That single bow costs 10 to 14 dB at 5.8 GHz and is invisible on a visual inspection.</p>

<h2>Tracing Seam Hot Spots With Micro-Loop Sweeps</h2>

<p>Press a snap cover cleanly onto its soldered PCB frame and slide a <code>3 mm</code> H-field loop probe along the full outer seam at constant <code>2 mm</code> elevation. Keep probe orientation perpendicular to the metal wall per our <a href="/near-field-probe-loop-orientation-guide/">probe loop alignment protocol</a>. Sweep slowly — under 5 mm/s — because the leakage peak between two dimples is narrower than the probe diameter and a fast pass averages it into the noise floor, producing a false pass.</p>

<p>On sparsely pinned two-piece frames, signal amplitude jumps sharply right between neighboring retention dimples whenever rim span crosses <code>&lambda;/20</code>. At 5.8 GHz, <code>&lambda;/20</code> is 2.6 mm in air, so even a tight 4.5 mm dimple pitch is already past the limit; the practical rule is that the dimple bridge must stay below <code>&lambda;/20</code> at the highest harmonic you care about, which for a 5.8 GHz Wi-Fi spur means 2.6 mm — achievable only with a continuous spring-finger rim or a soldered lid. Run quick cutoff math inside our <a href="/calculator/">skin depth and slot cutoff calculator</a> to see whether tightening dimple spacing from <code>10 mm</code> down to <code>4.5 mm</code> eliminates a target Wi-Fi spur.</p>

<figure class="emc-fig">
  <img src="/charts/rf-seam-dimple-probe-sweep-macro.webp" alt="Miniature circular H-field probe hovering over snap-fit retention dimples along a two-piece shield seam" width="1280" height="720" loading="lazy" decoding="async" />
  <figcaption>Pinpointing localized seam leakage peaks directly between snap-lid retention dimples along a two-piece rim.</figcaption>
</figure>

<p>Three shop-floor failure modes dominate the false-pass and false-fail data:</p>

<p><strong>Oxide build on the mating land.</strong> Matte tin over brass grows a 0.05–0.15 &micro;m oxide film within weeks of humidity exposure; at 5.8 GHz the skin depth in tin is only 0.87 &micro;m, so a resistive film of even 20 m&Omega; per contact raises the seam transfer impedance enough to drop attenuation 6 to 10 dB. Specify a wiped contact or a gold-flash dimple land where the seam must hold past 3 GHz.</p>

<p><strong>Spring fatigue after thermal cycling.</strong> A half-hard cover relaxed by 100 thermal cycles at &minus;40 to +105 &deg;C loses 0.05–0.10 mm of dimple deflection, which is the entire interference budget. Use spring-temper C7521 or phosphor bronze for the lid, and verify deflection with a 0.02 mm feeler gauge at the center of each bay after shock.</p>

<p><strong>Corner relief slots on folded one-piece cans.</strong> A 1.8 mm open relief at a folded corner is a vertical slot with a half-wave resonance near 4.2 GHz when loaded by the cavity; it leaks as badly as a sparse two-piece lid. Overlap tabs or a drawn corner radius under 0.5 mm closes it.</p>

<h2>How Snap-Lid Spring Fatigue &amp; Surface Oxide Shift Attenuation</h2>

<p>Even an initially quiet two-piece shield loses <code>6 to 12 dB</code> across 2.4–5.8 GHz if thermal cycling or drop shock loosens lid flange clamping tension. Specify half-hard or spring-temper covers paired with ductile matte-tin or bare C7521 dimples rather than hard passive oxides that build &gt;50 milliohm seam resistance over humidity exposure. The transfer-impedance view is the useful one: seam SE in dB tracks <code>20&middot;log<sub>10</sub>(Z<sub>t</sub> &middot; L / (2&pi; &middot; r &middot; Z<sub>0</sub>))</code>, so doubling the unbonded length <code>L</code> costs 6 dB and doubling contact resistance costs another 6 dB — the two failure modes compound multiplicatively, which is why aged sparse lids collapse so fast.</p>

<p>Compare cavity seam degradation mechanisms alongside our <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">skin depth and seam aperture limits</a> under <a href="https://webstore.iec.ch/en/publication/64645" rel="noopener noreferrer">CISPR 25</a> validation benches. Reject any two-piece lid whose post-aging seam sweep shows a peak more than 8 dB above the adjacent dimple baseline, or whose measured contact resistance exceeds 30 m&Omega; at any dimple.</p>

<h2>Which Topology Survives 5.8 GHz Without Over-Engineering?</h2>

<p><strong>Choose deep-drawn or overlapped 1-piece cans past 5 GHz:</strong> Critical mmWave dividers and dense VCO oscillators require continuous corner-free walls or overlapped folded seams. A drawn can with a 0.4 mm corner radius and a full-perimeter solder fillet keeps seam transfer impedance below 5 m&Omega; and holds 46–58 dB through 5.8 GHz with no aging path.</p>

<p><strong>Use dense 4–5 mm dimpled 2-piece kits during high-mix RF tuning:</strong> Easy probe access during EVT/DVT outweighs minor &gt;4 GHz margin loss once dimple spacing stays strictly below <code>&lambda;/20</code> at the highest harmonic of concern, and once the frame flange flatness is held to 0.05 mm over any 40 mm span. Anything looser converts the lid into a slot array.</p>

<p><strong>Spot-check both PCB edge leakage and lid center radiation:</strong> Poor seam grounding injects currents down external vias cleanly past even solid drawn covers. Probe the board edge at the shield perimeter and the lid center on every build; a lid that reads quiet while the board edge reads hot means the seam is fine and the ground via fence is not.</p>

<p>The verdict is mechanical, not metallurgical: continuous seam wins above 3 GHz, dense dimples with controlled flatness and spring temper win below it, and every millimetre of unbonded rim is a slot you did not design.</p>
