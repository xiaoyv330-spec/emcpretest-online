---
title: "TEM Cell Magnetic vs. Electric Shielding Calibration Guide"
seoTitle: "TEM Cell Magnetic vs Electric Shielding Calibration Guide"
description: "Why split TEM cell coupon fixtures diverge between electric-field and low-frequency magnetic H-field shielding attenuation from 10 MHz to 1 GHz."
pubDate: 2027-03-29T10:25:47Z
updatedDate: 2027-03-29T10:25:47Z
authorId: "shielding-physics-desk"
category: "Bench Fixtures"
standardRef: "IEEE Std 299"
takeaway: "Flanged coaxial TEM coupon cells under IEEE Std 299 / ASTM D4935 principles measure predominantly far-field electric-wave reflection (Zw = 377 ohms), reporting 68.5 dB on 0.20 mm C7521 at 50 MHz. Under near-field low-impedance magnetic loop excitation (Zw < 377 ohms), actual shielding on the same alloy drops to 42.1 dB at 50 MHz and 24.5 dB at 10 MHz. Calibrating open-aperture S21 baselines separates true material absorption from fixture dynamic range leakage."
chartImage: "/charts/tem-cell-magnetic-shielding-vs-electric-coupling-calibration.webp"
ogImage: "/charts/tem-cell-magnetic-shielding-vs-electric-coupling-calibration-og.jpg"
chartAlt: "Line chart comparing far-field electric TEM mode attenuation versus near-field magnetic loop attenuation from 10 MHz to 1 GHz on 0.20 mm C7521"
figcaption: "Normalized VNA insertion-loss shielding effectiveness on 0.20 mm C7521 nickel silver strip, contrasting far-field E-mode reflection against low-impedance H-field loop coupling."
related:
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
  - "near-field-probe-loop-orientation-guide"
faqs:
  - q: "Why does a thin C7521 coupon read 65+ dB in a coaxial TEM holder yet fail near a buck inductor?"
    a: "Standard TEM fixtures simulate a 377-ohm plane wave dominated by high surface reflection loss. Near a switching inductor, wave impedance is low (<20 ohms magnetic), causing surface reflection to collapse so only skin-depth absorption remains."
  - q: "How do I prevent RF leakage around the clamp bolts of a split TEM fixture?"
    a: "Use a dual-coupon reference specimen that preserves identical capacitive dielectric spacing across the flange faces without blocking the center aperture, plus calibrated torque on all perimeter screws."
  - q: "What minimum VNA dynamic range is needed before measuring solid 0.20 mm metal strips?"
    a: "Verify open-thru versus shorted-port noise floor headroom of at least 85 dB with 100 Hz IF bandwidth; otherwise fixture gasket leakage masquerades as metal penetration above 100 MHz."
  - q: "Can a split TEM cell evaluate two-piece snap-lid seam resistance?"
    a: "Only if the test sample specifically includes the overlap seam crossing the center coaxial window; uniform stamped coupons measure bulk metal properties rather than contact dimple transfer impedance."
citations:
  - code: "IEEE Std 299"
    title: "IEEE Std 299 — Standard Method for Measuring the Effectiveness of Electromagnetic Shielding Enclosures"
    publisher: "IEEE"
    url: "https://standards.ieee.org/ieee/299/3090/"
  - code: "ASTM B122"
    title: "ASTM B122 / B122M — Copper-Nickel-Zinc Alloy (Nickel Silver) Plate, Sheet, Strip"
    publisher: "ASTM International"
    url: "https://store.astm.org/b0122_b0122m-26.html"
  - code: "NIST SP 1177"
    title: "NIST Special Publication 1177 — Materials and Metrology Reference"
    publisher: "NIST"
    url: "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1177.pdf"
---

## Why Plane-Wave Coaxial Fixtures Overstate Low-Frequency Magnetic Shielding

Engineers comparing candidate EMI shield strips frequently send flat 0.20 mm blanks to a material test bench using a flanged coaxial TEM holder modeled after <a href="https://standards.ieee.org/ieee/299/3090/" rel="noopener noreferrer">IEEE Std 299</a> enclosure standards. A two-port Vector Network Analyzer (VNA) reports 66 dB insertion loss at 25 MHz and 71 dB at 100 MHz for non-magnetic <a href="https://store.astm.org/b0122_b0122m-26.html" rel="noopener noreferrer">ASTM B122 C7521 nickel silver</a>. Satisfied with a 70 dB number, the mechanical team builds an identical 0.20 mm housing over a 2.2 MHz DC-DC buck stage—only to discover on the pre-compliance table that 15 to 40 MHz magnetic H-field spurs drop by barely 14 dB.

No VNA instrument fault occurred. Rather, the coaxial TEM fixture enforces a pure TEM wave whose transverse electric-to-magnetic ratio equals the intrinsic free-space impedance `Z0 = 377 Ohm`. When that high-impedance wave meets copper-nickel alloy having bulk impedance `Zm ~ 0.002 Ohm`, extreme impedance mismatch reflects nearly all incident E-field energy back toward Port 1 before skin-depth absorption even enters the picture.

By contrast, an unshielded wire-wound power inductor sitting 2 mm beneath a PCB shield wall radiates a predominantly magnetic near field where wave impedance `Zw = 2 * pi * f * mu_0 * r` drops below `10 Ohm`. Under low-impedance magnetic coupling, reflection loss `R_H` shrinks drastically, forcing bulk skin-depth absorption loss `A_dB` to perform almost all the attenuation work. Without adjusting calibration fixtures for magnetic loop excitation, coaxial plane-wave data systematically hides low-frequency permeability shortages.

## Plane-Wave Impedance (377 Ohm) vs. Magnetic Loop Impedance (Zw)

Writing down Schelkunoff's complete three-term Shielding Effectiveness (SE) model clarifies why identical 0.20 mm coupons behave differently across E-mode and H-mode test benches:

`SE (dB) = R_dB + A_dB + B_dB`

Absorption loss `A_dB` depends solely on metal thickness `t` (mm), frequency `f` (MHz), relative permeability `mu_r`, and relative copper conductivity `sigma_r`:

`A_dB = 131.4 * t_mm * sqrt(f_MHz * mu_r * sigma_r)`

For 0.20 mm C7521 (`mu_r = 1.0`, `sigma_r = 0.06`), at `10 MHz`, `A_dB = 131.4 * 0.20 * sqrt(10 * 1.0 * 0.06) = 20.36 dB`. Meanwhile, reflection loss `R_H` for a near-field magnetic source at distance `r` (meters) follows:

`R_H (dB) = 14.6 + 10 * log10((f_Hz * r_m^2 * sigma_r) / mu_r)`

Notice how `R_H` is weakest when frequency `f` and source-to-wall spacing `r` are tiny! While plane-wave `R_E` climbs steeply as frequency decreases, magnetic near-field `R_H` collapses at low frequencies—falling toward single digits at 1-10 MHz. Only when testing coupons inside a split dual-loop magnetic fixture alongside standard coaxial E-mode holders can a lab quantify both tails of the shielding curve; check <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">skin-depth and seam-aperture attenuation modeling</a> for thin-gauge frequency transitions.

<div class="emc-data-wrap">
<table>
  <caption>TEM Electric Mode vs. Dual-Loop Magnetic Fixture Calibration Metrics (0.20 mm C7521 Coupon)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency</th>
      <th scope="col">E-Mode Plane Wave SE</th>
      <th scope="col">H-Loop Near-Field SE</th>
      <th scope="col">E - H Gap (dB)</th>
      <th scope="col">Empty Thru Noise Floor</th>
      <th scope="col">Minimum Fixture Dynamic Margin</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>10 MHz</td>
      <td>64.0 dB</td>
      <td>24.5 dB</td>
      <td>39.5 dB</td>
      <td>-94.0 dB</td>
      <td>+30.0 dB</td>
    </tr>
    <tr>
      <td>25 MHz</td>
      <td>66.2 dB</td>
      <td>33.8 dB</td>
      <td>32.4 dB</td>
      <td>-92.0 dB</td>
      <td>+25.8 dB</td>
    </tr>
    <tr>
      <td>50 MHz</td>
      <td>68.5 dB</td>
      <td>42.1 dB</td>
      <td>26.4 dB</td>
      <td>-90.5 dB</td>
      <td>+22.0 dB</td>
    </tr>
    <tr>
      <td>100 MHz</td>
      <td>71.0 dB</td>
      <td>51.6 dB</td>
      <td>19.4 dB</td>
      <td>-89.0 dB</td>
      <td>+18.0 dB</td>
    </tr>
    <tr>
      <td>250 MHz</td>
      <td>73.2 dB</td>
      <td>61.0 dB</td>
      <td>12.2 dB</td>
      <td>-86.5 dB</td>
      <td>+13.3 dB</td>
    </tr>
    <tr>
      <td>500 MHz</td>
      <td>74.0 dB</td>
      <td>66.4 dB</td>
      <td>7.6 dB</td>
      <td>-85.0 dB</td>
      <td>+11.0 dB</td>
    </tr>
  </tbody>
</table>
</div>

## Worked Calibration Procedure: Open-Window Thru vs. Flange Leak Floor

Any split TEM flange cell leaks RF energy around bolted flanges unless calibrated cleanly with a matched reference ring. Follow this exact VNA calibration sequence before logging coupon numbers:

1. **Zero-Coupon Shorted Flange Noise Check:** Clamp a solid 1.0 mm copper plate across the full flange outer diameter (covering both center conductor and outer ring continuously) with calibrated `3.5 N-m` bolt torque. Record `S21_floor` from 10 MHz to 1 GHz at `100 Hz` IF bandwidth. Any region where `S21_floor` rises above `-85 dB` reflects flange perimeter gap leakage rather than sample penetration.
2. **Dual-Ring Reference Normalization:** Load the open annular reference coupon (outer flange contact ring + center contact dot with an open air window between them). Record `S21_ref(f)`. Storing this reference corrects for slight series inductance and capacitance added by bolted gasket compression.
3. **Sample Load & Insertion Loss Delta:** Swap in the stamped `0.20 mm` EMI alloy test disc of identical clamping thickness. Calculate net shielding effectiveness via `SE(f) = |S21_ref(f)| - |S21_load(f)|`.
4. **Magnetic Near-Field Loop Verification Check:** For sub-50 MHz power-converter materials comparison (such as checking SPTE tinplate ferromagnetic gain versus non-magnetic C7521), mount two matched `15 mm` shielded H-field loops coaxially across a `2 mm` gap over the flat sample coupon; maintain fixed `3 mm` probe standoff using a Delrin collar per <a href="/notes/near-field-probe-loop-orientation-guide/">loop probe orientation protocol</a> and verify dimensional tolerances per <a href="https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1177.pdf" rel="noopener noreferrer">NIST materials metrology references</a>.

## Five Fixture Traps That Corrupt Bench Attenuation Plots

When an engineering bench produces noisy or flat attenuation numbers between 10 MHz and 1 GHz, isolate these five physical fixture artifacts first:

- **Oxide tarnish at flange contact shoulders:** Unplated bare alloys sitting in lab humidity develop insulating surface films that add contact resistance across the outer coax ring, falsely suppressing reference `S21` by 3-6 dB. Lightly buff outer contact margins with 1200-grit abrasive cloth and wipe clean with isopropyl alcohol right before clamping.
- **Excessive VNA IF bandwidth (&gt; 1 kHz):** Narrowing IF bandwidth from 10 kHz to 100 Hz adds 20 dB of thermal noise headroom without buying amplifiers, exposing true 70+ dB coupon slopes cleanly.
- **Unbalanced bolt torque around split holders:** Tightening two flange bolts sequentially tilts the inner face by 0.04 mm, opening a circumferential slot that resonates sharply above 650 MHz. Always star-torque six bolts in two progressive passes.
- **Probe loop capacitive pickup on H-mode checks:** Unshielded coaxial loops respond simultaneously to electric E-fields when held near a high-dv/dt signal generator. Confirm loop balance by rotating the probe 180 degrees around its axis; true magnetic readings invert phase cleanly with less than 1.5 dB magnitude shift.
- **Extrapolating coupon SE to castellation shields:** Even a 90 dB solid metal sheet yields barely 24 dB once mounted over a slotted perimeter solder ring exceeding &lambda;/20; treat coupon tests strictly as raw alloy verification before stamping prototype cavities.

## Quantifying Dual-Loop H-Field Calibration Sensitivity

In a dual-loop magnetic test bench, slight variation in axial loop spacing (`2.0 mm` vs `3.5 mm`) dramatically changes near-field mutual inductance `M` between transmit and receive loops. Because `M` decays roughly with the cube of separation distance (`1 / r^3`) in the reactive zone, a `0.5 mm` spacer slip between empty calibration and coupon insertion alters baseline coupling by `3.2 dB`—wiping out subtle differences between `0.15 mm` and `0.20 mm` metal strips. Always machine interlocking Delrin step collars so both empty-air normalization and coupon-inserted scans lock the loop heads at identical center-to-center spacing (`&plusmn;0.05 mm`).

<figure class="eng-svg-box"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 290" role="img" aria-label="Dual-loop near-field H-mode coupon fixture showing transmit coil, metal specimen barrier, Delrin standoff collar, and receive loop"><rect x="0" y="0" width="820" height="290" fill="#ffffff"/><text x="24" y="28" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0f172a">Dual-Loop H-Field Coupon Fixture vs. Flanged E-Mode TEM Cell</text><rect x="65" y="70" width="320" height="175" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/><text x="225" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#1d4ed8">Coaxial TEM Holder (Zw = 377 Ohm)</text><polygon points="105,155 190,115 190,195" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/><polygon points="345,155 260,115 260,195" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/><rect x="218" y="108" width="14" height="94" fill="#64748b"/><text x="225" y="224" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">Surface Reflection R_E Dominates</text><rect x="430" y="70" width="325" height="175" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/><text x="592" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#b45309">Dual-Loop Magnetic Fixture (Zw &lt; 20 Ohm)</text><circle cx="520" cy="155" r="26" fill="none" stroke="#b45309" stroke-width="3"/><text x="520" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#b45309">Tx Loop</text><rect x="586" y="108" width="12" height="94" fill="#0f766e"/><circle cx="664" cy="155" r="26" fill="none" stroke="#1d4ed8" stroke-width="3"/><text x="664" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#1d4ed8">Rx Loop</text><text x="592" y="224" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">3.0 mm Delrin Gap · Tests Skin Absorption</text></svg><figcaption>Flanged TEM holders inject 377-&Omega; plane waves dominated by surface reflection, whereas dual-loop fixtures match low-impedance H-field inductor coupling.</figcaption></figure>

Combine both E-mode and H-mode test reports into a single material qualification sheet whenever evaluating coated SPTE steel versus bare nickel silver strips. Above 300 MHz, both alloys converge rapidly inside the 377-&Omega; TEM holder because finite aperture dimensions—not metal sheet resistivity—cap total enclosure shielding effectiveness well below 80 dB. Below 50 MHz, however, dual-loop H-field sweeps immediately reveal the skin-depth and relative permeability advantage of ferromagnetic steel underplates over non-magnetic copper alloys around high-current power inductors.

Document every dual-loop scan alongside ambient temperature, VNA IF bandwidth, source output power (`0 dBm` vs `+10 dBm`), and exact specimen rolling orientation relative to the loop winding plane so production coil lots can be re-screened quickly against the identical baseline template whenever raw strip suppliers change.
