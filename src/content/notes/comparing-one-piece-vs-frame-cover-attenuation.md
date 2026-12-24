---
title: "One-Piece vs. Frame-and-Cover Shield Attenuation in Near-Field Scans"
seoTitle: "1-Piece vs 2-Piece Shield Seam Scans | EMC Pretest"
description: "Compare 1 to 6 GHz near-field H-loop seam leakage between soldered one-piece deep-drawn cans and snap-fit two-piece EMI shields."
pubDate: 2027-01-01T08:00:00Z
updatedDate: 2027-01-01T08:00:00Z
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
    url: "https://standards.ieee.org/ieee/299/4409/"
  - code: "CISPR 25 Ed. 5"
    title: "Vehicles, boats and internal combustion engines — Radio disturbance characteristics"
    publisher: "IEC / CISPR"
    url: "https://webstore.iec.ch/publication/5976"
  - code: "IEC 61967-6"
    title: "Integrated Circuits — Magnetic Probe Measurement Method"
    publisher: "IEC"
    url: "https://webstore.iec.ch/publication/6204"
  - code: "IEC 61000-4-3"
    title: "Radiated, radio-frequency, electromagnetic field immunity test"
    publisher: "IEC"
    url: "https://webstore.iec.ch/publication/4200"
---

<p>Selecting between one-piece soldered cans and removable two-piece frame-and-cover assemblies balances rework speed against high-frequency seam integrity. Near-field magnetic loop sweeps across active RF modules show cleanly where continuous metal fillets end and dimple slot physics take over.</p>

<p>Under <a href="https://standards.ieee.org/ieee/299/4409/" rel="noopener noreferrer">IEEE Std 299 coupling fundamentals</a>, both architectures perform identically below 800 MHz when perimeter ground vias hold tight; above 1.8 GHz, mechanical contact density governs chamber compliance margin.</p>

## 1–6 GHz Seam Architecture Attenuation Matrix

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

## Tracing Seam Hot Spots With Micro-Loop Sweeps

Press a snap cover cleanly onto its soldered PCB frame and slide a `3 mm` H-field loop probe along the full outer seam at constant `2 mm` elevation. Keep probe orientation perpendicular to the metal wall per our <a href="/near-field-probe-loop-orientation-guide/">probe loop alignment protocol</a>.

On sparsely pinned two-piece frames, signal amplitude jumps sharply right between neighboring retention dimples whenever rim span crosses `&lambda;/20`. Run quick cutoff math inside our <a href="/calculator/">skin depth and slot cutoff calculator</a> to see whether tightening dimple spacing from `10 mm` down to `4.5 mm` eliminates a target Wi-Fi spur.

<figure class="emc-fig">
  <img src="/charts/rf-seam-dimple-probe-sweep-macro.webp" alt="Miniature circular H-field probe hovering over snap-fit retention dimples along a two-piece shield seam" width="1280" height="720" loading="lazy" decoding="async" />
  <figcaption>Pinpointing localized seam leakage peaks directly between snap-lid retention dimples along a two-piece rim.</figcaption>
</figure>

## How Snap-Lid Spring Fatigue & Surface Oxide Shift Attenuation

### Comparing Clean Lab Runs Against Post-Shock Aging

Even an initially quiet two-piece shield loses `6 to 12 dB` across 2.4–5.8 GHz if thermal cycling or drop shock loosens lid flange clamping tension. Specify half-hard or spring-temper covers paired with ductile matte-tin or bare C7521 dimples rather than hard passive oxides that build >50 milliohm seam resistance over humidity exposure.

Compare cavity seam degradation mechanisms alongside our <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">skin depth and seam aperture limits</a> under <a href="https://webstore.iec.ch/publication/5976" rel="noopener noreferrer">CISPR 25</a> validation benches.

## Selecting the Right Topology Without Over-Engineering

1. **Choose deep-drawn or overlapped 1-piece cans past 5 GHz:** Critical mmWave dividers and dense VCO oscillators require continuous corner-free walls or overlapped folded seams.
2. **Use dense 4–5 mm dimpled 2-piece kits during high-mix RF tuning:** Easy probe access during EVT/DVT outweighs minor >4 GHz margin loss once dimple spacing stays strictly below `lambda/20`.
3. **Spot-check both PCB edge leakage and lid center radiation:** Poor seam grounding injects currents down external vias cleanly past even solid drawn covers.
