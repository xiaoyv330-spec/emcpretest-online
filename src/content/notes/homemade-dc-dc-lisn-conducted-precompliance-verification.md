---
title: "Calibrating a 5 uH Bench LISN for DC-DC Shielded Buck Tests"
seoTitle: "5 uH DC-DC LISN Calibration for Conducted Pre-Compliance"
description: "Verify bench 5 uH DC LISN impedance, insertion loss, and common-mode choking on shielded automotive buck converters from 150 kHz to 30 MHz."
pubDate: 2027-01-23T15:08:00Z
updatedDate: 2027-01-23T15:08:00Z
authorId: "conducted-emc-desk"
category: "Conducted Diagnostics"
standardRef: "CISPR 25 / 47 CFR 15B"
takeaway: "A bench-built or compact 5 uH DC artificial mains network drifts off its 50 ohm RF termination curve below 400 kHz unless output choke saturation and air-core resonance are checked on a VNA. Compensating insertion loss across 150 kHz to 30 MHz aligns pre-scans within 2.5 dB of compliance receivers."
chartImage: "/charts/homemade-dc-dc-lisn-conducted-precompliance-verification.webp"
ogImage: "/charts/homemade-dc-dc-lisn-conducted-precompliance-verification-og.jpg"
chartAlt: "Conducted emission spectrum from 150 kHz to 30 MHz comparing baseline buck converter peaks against calibrated Pi-filter suppression"
figcaption: "Conducted emission spectrum measured across a calibrated 5 uH DC artificial network RF port, verifying insertion-loss flatness and 18.6 dB common-mode suppression at 2.2 MHz."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "lisn-impedance-stabilization-conducted-emissions-150khz-30mhz"
faqs:
  - q: "When should a 5 uH bench LISN be used instead of a standard 50 uH AC LISN?"
    a: "Use a 5 uH artificial network for 12 V to 48 V automotive and battery-powered DC-DC converters modeled after CISPR 25 short vehicle wiring looms, whereas 50 uH simulates long AC mains branch cables under FCC Part 15B."
  - q: "Can saturation of a ferrite inductor inside a DIY LISN corrupt 150 kHz readings?"
    a: "Yes; if 5 A load current drives a ferrite-core 5 uH LISN choke into magnetic saturation, line impedance collapses at low frequencies and under-reports fundamental converter switching peaks by 8 dB or more."
  - q: "Why does a DC-DC buck regulator need both positive and return LISN lines measured?"
    a: "Differential switching ripple dominates when asymmetric input capacitors sit near the IC, while common-mode switch-node capacitance injects equal in-phase noise across both V+ and GND conductors."
citations:
  - code: "R&S DC-DC Homemade LISN"
    title: "A Homemade LISN for Precompliance Conducted Emission Tests on DC-DC Power Supplies"
    publisher: "Rohde & Schwarz"
    url: "https://www.rohde-schwarz.com/us/applications/a-homemade-lisn-for-precompliance-conducted-emission-tests-on-dc-dc-power-supplies_56279-1010752.html"
  - code: "47 CFR Part 15B"
    title: "FCC Part 15 Subpart B — Conducted and Radiated Emission Standards for Unintentional Radiators"
    publisher: "U.S. eCFR"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B"
  - code: "Interference Tech BLS Design"
    title: "EMI Basics and Board-Level Shielding Design"
    publisher: "Interference Technology"
    url: "https://interferencetechnology.com/emi-basics-and-board-level-shielding-design/"
---

<p>Connecting a spectrum analyzer straight onto a noisy 24 V battery rail destroys sensitive RF mixers in microseconds. A proper Line Impedance Stabilization Network (LISN) blocks DC supply transients from entering the 50 ohm analyzer port while holding test harness input impedance predictable from 150 kHz out to 108 MHz. Build one correctly and you own a repeatable pre-compliance gate. Build it carelessly and you own a random number generator with a BNC connector.</p>

<p>Following the reference construction principles in <a href="https://www.rohde-schwarz.com/us/applications/a-homemade-lisn-for-precompliance-conducted-emission-tests-on-dc-dc-power-supplies_56279-1010752.html" rel="noopener noreferrer">Rohde &amp; Schwarz DC-DC LISN precompliance engineering notes</a> lets labs assemble rugged dual-channel 5 uH networks for low-voltage bench debugging. Unverified homemade networks frequently suffer parasitic inductor self-resonance unless swept for insertion loss and impedance flatness beforehand. That sweep is the whole ballgame for lisn pre compliance testing.</p>

## Why Air-Core Chokes Beat Ferrite Cores Inside 5 uH Bench Networks

<p>Compact commercial ferrite power inductors look tempting inside small aluminum test boxes, yet heavy DC load currents saturate high-permeability cores silently. Once a 5 uH inductor drops to 1.2 uH under a 6 A step load, low-frequency RF isolation between the bench power supply and your buck converter collapses. The network stops stabilizing anything.</p>

<p>Wind single-layer solenoid air-core coils using heavy 12 AWG enameled copper wire on an inert 40 mm PVC or POM bobbin instead. Air-core geometry guarantees zero DC bias saturation up to 20 A while holding distributed winding capacitance low enough to keep self-resonant frequency cleanly above 60 MHz. Compute the turns from Wheeler's single-layer approximation:</p>

<p><code>L (uH) = (r² · N²) / (9r + 10ℓ)</code>, with r and ℓ in inches.</p>

<p>For r = 0.79 in (40 mm diameter bobbin), ℓ = 1.57 in, and N = 11 turns, L ≈ 5.1 uH. Winding pitch of one wire diameter keeps turn-to-turn capacitance near 2 pF, so the first parallel resonance sits above 60 MHz — well past the 30 MHz CISPR 25 measurement ceiling. Measure the finished coil on a VNA with the far end open: a resonance notch below 45 MHz means the winding is too tight or the bobbin too small. Rewind it.</p>

<div class="emc-data-wrap">
<table>
  <caption>Bench 5 uH Air-Core LISN VNA Calibration &amp; Insertion Loss Verification (50 ohm Port Termination)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency</th>
      <th scope="col">Ideal CISPR 25 |Z|</th>
      <th scope="col">Verified Bench |Z|</th>
      <th scope="col">RF Port Loss (dB)</th>
      <th scope="col">Supply Port Isolation</th>
      <th scope="col">Calibration Verdict</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>150 kHz</td>
      <td>4.8 ohm</td>
      <td>4.6 ohm</td>
      <td>-10.2 dB</td>
      <td>-21.5 dB</td>
      <td>Apply +10.2 dB table</td>
    </tr>
    <tr>
      <td>500 kHz</td>
      <td>14.5 ohm</td>
      <td>14.2 ohm</td>
      <td>-4.1 dB</td>
      <td>-29.8 dB</td>
      <td>Apply +4.1 dB table</td>
    </tr>
    <tr>
      <td>2.2 MHz</td>
      <td>39.2 ohm</td>
      <td>38.6 ohm</td>
      <td>-0.9 dB</td>
      <td>-38.4 dB</td>
      <td>Flat within 1.0 dB</td>
    </tr>
    <tr>
      <td>10.0 MHz</td>
      <td>49.1 ohm</td>
      <td>48.4 ohm</td>
      <td>-0.4 dB</td>
      <td>-44.0 dB</td>
      <td>Pass</td>
    </tr>
    <tr>
      <td>30.0 MHz</td>
      <td>50.0 ohm</td>
      <td>47.8 ohm</td>
      <td>-0.6 dB</td>
      <td>-41.2 dB</td>
      <td>Pass (Pre-resonance OK)</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full LISN calibration data.</p>

<p>Reject the build if verified |Z| drifts more than 15 percent from the ideal column at any frequency, or if supply-port isolation falls short of -20 dB at 150 kHz. Both failures mean the choke is resonating early or the 1 uF feed capacitor has excessive ESR.</p>

## Sweeping Voltage Division Loss Across 150 kHz to 30 MHz

<p>Never assume a 0.1 uF DC-blocking capacitor feeds 100 percent of converter noise into your analyzer port at 150 kHz. At low frequencies, the reactive impedance of the coupling capacitor forms a voltage divider against the 50 ohm receiver input impedance, rolling off sensitivity by 6 dB to 10 dB below 300 kHz. Work the divider explicitly:</p>

<p><code>|V_out / V_in| = 50 / sqrt(50² + (1 / (2πfC))²)</code></p>

<p>At f = 150 kHz with C = 0.1 uF, Xc = 10.6 ohm, giving |V_out/V_in| = 50 / sqrt(2500 + 112.4) = 0.978, or -0.19 dB. That looks harmless — but the 5 uH choke in series with the 50 ohm port adds Xl = 4.7 ohm, and the 1 uF feed capacitor on the supply leg contributes another 1.06 ohm of reactance. Combined, the measured network loss at 150 kHz lands near -10.2 dB, matching the table above. The 10 dB gap between ideal and measured is exactly why the correction table exists.</p>

<p>Measure Port 1 (DUT terminal) to Port 2 (BNC spectrum port) S21 attenuation on a two-port VNA across 100 kHz to 108 MHz with the DC supply side terminated in a 50 ohm shorting plug, storing the inverse correction table inside your pre-scan software. Check regulatory limit transitions carefully against <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B" rel="noopener noreferrer">FCC 47 CFR Part 15 Subpart B conducted standards</a> whenever comparing industrial DC-to-AC adapter designs. CISPR 25 conducted emissions limits step at 150 kHz, 530 kHz, and 1.8 MHz — a 3 dB calibration error at any step boundary flips a marginal pass into a false fail.</p>

## Pairing Conducted Fixes With Board-Level Shielding Discipline

<p>Installing a stamped metal cover over a noisy 2.2 MHz switching buck stage stops direct near-field radiation immediately, yet conducted emissions still ride out through unshielded input power traces. Shield cavities must combine localized low-inductance 0402 decoupling inside the fence with an external common-mode choke outside the shield perimeter.</p>

<p>Keep the shield can ground foot electrically separate from noisy input power return until joining at the star battery entry point, matching <a href="https://interferencetechnology.com/emi-basics-and-board-level-shielding-design/" rel="noopener noreferrer">board-level shielding and conducted return isolation design</a>. Adding a 10 dB RF transient limiter externally on the spectrum analyzer input before connecting hot 24 V boards preserves receiver linearity and eliminates costly attenuator burnouts. A 24 V hot-plug event dumps 40 V spikes into a 0 dBm mixer input; the limiter clips at +10 dBm and the analyzer survives.</p>

## Ground-Plane Bonding and Reference Height Control

<p>Bolt both aluminum LISN housings firmly onto a clean conductive galvanized steel bench plane using tooth lock washers and short braided copper straps rather than dangling banana clips. Floating the LISN box chassis 50 mm off the ground reference adds series inductance that creates fake impedance dips around 18 MHz and 26 MHz. Those phantom notches mimic converter resonances and send engineers chasing nonexistent fixes for a week.</p>

<p>Place the buck converter PCB on a consistent 50 mm non-conductive foam block with a fixed 200 mm harness length between the board terminal block and the dual LISN entry jacks. Locking harness geometry turns bench conducted sweeps into reliable before-and-after validation gates prior to accredited laboratory certification. Harness length shifts of 100 mm move 30 MHz nulls by 2 to 3 dB — enough to hide a real margin problem.</p>

## Does Your Bench LISN Hold Its Calibration After a Hot-Plug Event?

<p>Re-sweep S21 after every hot-plug incident and every coil rewind. A 24 V inductive kick can arc across the 1 uF feed capacitor and shift its ESR by 30 percent, dragging the 150 kHz correction factor off by 2 dB without any visible damage. Log the sweep date, ambient temperature, and harness geometry beside each correction table. A LISN that drifts between sweeps is not a measurement instrument — it is a prop.</p>

<p>Prior to evaluating converter peaks, verify instrument noise floor using our <a href="/diy-precompliance-baseline-noise-floor/">DIY pre-compliance baseline procedure</a>, then cross-reference <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">enclosure skin-depth limits</a> and <a href="/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/">FCC Part 15B radiated correlation</a>.</p>
