---
title: "LISN Conducted Emissions Pre-Testing from 150 kHz to 30 MHz"
seoTitle: "LISN Conducted Emissions Pre-Test: 150 kHz to 30 MHz"
description: "Using a 50 ohm / 50 uH LISN and 0/180-degree hybrid combiner to separate differential and common-mode noise under 47 CFR 15.107."
pubDate: 2026-12-24T03:34:52Z
updatedDate: 2026-12-24T04:07:45Z
authorId: "conducted-emc-desk"
category: "Conducted EMC"
standardRef: "47 CFR 15.107"
takeaway: "Conducted pre-scans on a 50 ohm / 50 uH LISN cannot tell differential switching ripple from parasitic common-mode noise on a single spectrum trace. Inserting a 0/180-degree hybrid combiner on a 65W supply isolates 64.5 dBuV DM fundamental ripple at 150 kHz and 18 dB CM dominance above 3 MHz."
chartImage: "/charts/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz.webp"
ogImage: "/charts/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz-og.jpg"
chartAlt: "LISN conducted emissions plot separating differential mode and common mode components from 150 kHz to 30 MHz"
figcaption: "0/180-degree hybrid combiner separation of a 65W AC-DC converter on a 50 ohm/50 uH LISN, showing DM dominance below 700 kHz and 18 dB CM dominance from 3 MHz to 12 MHz."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "skin-depth-shielding-enclosure-seam-aperture-attenuation-limits"
faqs:
  - q: "Why must a transient limiter always protect the spectrum analyzer input on a LISN?"
    a: "Powering an inductive AC supply on or off generates multi-hundred-volt switching transients at the LISN RF port that instantly destroy unprotected spectrum analyzer front-end mixers."
  - q: "What happens if I swap an X-capacitor value when common-mode noise is failing at 5 MHz?"
    a: "Line-to-neutral X-capacitors only shunt differential currents and leave common-mode chassis currents untouched, wasting board space without lowering the 5 MHz hump."
  - q: "How thick should the LISN ground bond strap be?"
    a: "Bond the LISN housing directly to the conductive reference ground plane using wide copper strap with a length-to-width ratio below 4:1 so chassis inductance stays under 15 nH at 30 MHz."
  - q: "Does 47 CFR 15.107 require both Quasi-Peak and Average measurements?"
    a: "Yes; Class B limits from 0.15 MHz to 30 MHz define separate Quasi-Peak and Average curves 10 dB apart, and failing either detector constitutes noncompliance."
citations:
  - code: "47 CFR 15.107"
    title: "47 CFR 15.107 — Conducted Emission Limits (150 kHz to 30 MHz)"
    publisher: "U.S. eCFR / FCC"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.107"
  - code: "EC EMC Guidance"
    title: "European Commission Electromagnetic Compatibility Directive Portal"
    publisher: "European Commission"
    url: "https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/electromagnetic-compatibility-emc-directive_en"
---
## Why Raw Line-and-Neutral Scans Waste Filter Redesigns

Testing AC-powered or industrial DC equipment against <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.107" rel="noopener noreferrer">47 CFR 15.107 conducted emission ceilings</a> measures total voltage developed across two 50 ohm resistors inside a Line Impedance Stabilization Network. Standard compliance receivers test Line and Neutral separately from 150 kHz to 30 MHz.

Because each line carries both differential-mode current and common-mode current simultaneously, a single combined trace cannot reveal which filter element to adjust. Adding X-capacitors to fix a common-mode peak at 4 MHz yields zero reduction while increasing board footprint.

Integrating a dual-line 50 uH LISN with a passive 0/180-degree RF hybrid splitter separates differential and common-mode noise cleanly on the engineering bench before submitting hardware under <a href="https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/electromagnetic-compatibility-emc-directive_en" rel="noopener noreferrer">European EMC Directive frameworks</a>.

## Ground Plane Bonding and Safety Limiter Setup

Mount the dual-channel LISN onto a continuous galvanized steel or copper reference ground plane measuring at least 1.5 m by 1.0 m. Elevate the device under test on a 0.4 m insulating wooden or foam block above the plane and keep excess AC cord bundled into a non-inductive figure-eight.

Bond the LISN chassis directly to the reference sheet using a flat copper strap rather than a round green safety wire. A round 30 cm ground lead adds 300 nH of inductance, distorting LISN termination impedance well below 15 MHz.

Always connect a 10 dB attenuator plus an inline PIN-diode transient limiter at the spectrum analyzer RF input before energizing the AC mains switch. Switching surges during cold startup routinely exceed +30 dBm and blow unprotected RF mixers.

<div class="emc-data-wrap">
<table>
  <caption>Separated DM vs CM Conducted Spectrum on 65W Flyback Supply (50 ohm / 50 uH LISN, 9 kHz RBW)</caption>
  <thead>
    <tr>
      <th scope="col">Frequency</th>
      <th scope="col">47 CFR 15.107 Class B QP</th>
      <th scope="col">DM Mode Level (dBuV)</th>
      <th scope="col">CM Mode Level (dBuV)</th>
      <th scope="col">Dominant Path</th>
      <th scope="col">Primary Filter Component</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>150 kHz</td>
      <td>66.0 dBuV</td>
      <td>64.5 dBuV</td>
      <td>49.2 dBuV</td>
      <td>Differential (+15.3 dB)</td>
      <td>0.22 uF X2 cap + DM choke</td>
    </tr>
    <tr>
      <td>350 kHz</td>
      <td>59.0 dBuV</td>
      <td>59.8 dBuV</td>
      <td>51.0 dBuV</td>
      <td>Differential (+8.8 dB)</td>
      <td>0.33 uF X2 cap upgrade</td>
    </tr>
    <tr>
      <td>1.5 MHz</td>
      <td>56.0 dBuV</td>
      <td>45.4 dBuV</td>
      <td>54.6 dBuV</td>
      <td>Common Mode (+9.2 dB)</td>
      <td>10 mH CM choke inductance</td>
    </tr>
    <tr>
      <td>3.0 MHz</td>
      <td>56.0 dBuV</td>
      <td>38.0 dBuV</td>
      <td>56.4 dBuV</td>
      <td>Common Mode (+18.4 dB)</td>
      <td>1.0 nF Y1 cap + Faraday shield</td>
    </tr>
    <tr>
      <td>12.0 MHz</td>
      <td>60.0 dBuV</td>
      <td>29.5 dBuV</td>
      <td>49.0 dBuV</td>
      <td>Common Mode (+19.5 dB)</td>
      <td>Bifilar CM choke SRF tuning</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Swipe horizontally to view full measurement table &rarr;</p>

## Targeting Differential Noise Below 1 MHz

In most off-line flyback and PFC power supplies, fundamental and low-order switching harmonics from 150 kHz to 700 kHz stem from pulsed differential input current. In our 65 W sample, the 350 kHz peak hit 59.8 dBuV DM, marginally violating the 59.0 dBuV Class B limit.

Doubling the primary X2 film capacitor from 0.1 uF to 0.33 uF immediately lowers source-side differential impedance, knocking 350 kHz DM down by 8 dB. Keep lead spacing on X-capacitors symmetrical and verify discharge bleed resistor safety margins per IEC 62368-1.

Also check leakage inductance built into the common-mode choke itself. Many toroidal CM chokes purposefully wind split bobbins with 1.5 percent leakage inductance to act as an integrated differential inductor, eliminating a separate DM core below 100 W.

## Suppressing Common-Mode Peaks Above 1.5 MHz

Once frequency climbs past 1.5 MHz, capacitive displacement currents jumping across the primary MOSFET drain heatsink and transformer inter-winding capacitance dominate the LISN reading. Here, the 3.0 MHz CM trace reached 56.4 dBuV, failing the 56.0 dBuV limit while DM sat 18 dB quieter.

Adding a copper foil Faraday shield inside the flyback transformer tied cleanly to primary DC-bulk return intercepts dv/dt current before it crosses to the secondary ground. Pair that shield with dual 1.0 nF Y1 capacitors while checking maximum touch leakage current limits.

If high-frequency CM humps persist between 10 MHz and 30 MHz, examine nearby secondary DC-DC stages using our <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">near-field probe buck troubleshooting workflow</a> and check enclosure grounding seams in our <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">shielding seam limits guide</a>.

## Resolution Bandwidth and Detector Calibration

Always configure the bench analyzer to a 9 kHz resolution bandwidth across the 150 kHz to 30 MHz band rather than using a 120 kHz radiated RBW. Using 120 kHz integrates broadband switching noise across a wider filter skirt and artificially inflates readings by up to 11 dB.

Before trusting absolute amplitudes, subtract the insertion loss of the hybrid combiner (typically 3.5 dB to 6.0 dB) plus the transient limiter attenuation. Recording a 10 MHz calibration tone directly into the limiter verifies the entire RF chain within 0.5 dB.

## Checking Common-Mode Choke Self-Resonance and Saturation

A common-mode choke rated at 15 mH at 10 kHz often drops below 200 ohm above 10 MHz if wound on a single-layer high-permeability core with excessive turn-to-turn capacitance. Compare sector-wound two-section chokes against single-layer toroidal chokes on a bench impedance analyzer before committing to a PCB footprint.

Also measure choke inductance while passing full rated AC RMS line current. Although balanced line and neutral currents nominally cancel inside the core, slight differential leakage or asymmetrical rectifier conduction can partially bias ultra-high-permeability nanocrystalline cores and collapse low-frequency attenuation.

## Safety Earth Lead Inductance in Class I Equipment

In three-wire Class I appliances carrying a protective earth (PE) conductor, common-mode Y-capacitors return noise currents straight down the green/yellow earth wire inside the AC power cord. Because a 1.5 m power cord adds roughly 1.2 uH of earth inductance, Y-capacitor effectiveness rolls off sharply above 8 MHz.

Bond the EMI filter PCB mounting standoffs directly to the metal enclosure near the IEC AC inlet socket rather than routing a 120 mm pigtail wire to the earth tab. Minimizing chassis return inductance restores 10 dB to 15 dB of high-frequency CM attenuation across the 10 MHz to 30 MHz region.

## Touch Current Limits vs Y-Capacitance Sizing

Never boost line-to-ground Y1 or Y2 capacitance indiscriminately just to force a 2 MHz conducted peak below limits. Under IEC 62368-1 and medical IEC 60601-1 safety rules, AC leakage current flowing through Y-capacitors to an accessible chassis must stay below strict touch-current caps (typically 0.25 mA to 0.75 mA for ITE, and far lower for patient-connected medical hardware).

For 240 VAC 50 Hz mains, keeping total Y-capacitance per line at or below 2.2 nF maintains safety leakage compliance while forcing designers to rely on higher CM choke inductance and transformer Faraday shielding instead of oversized Y-capacitors.

## Correlating LISN Conducted Peaks to 30-100 MHz Radiation

High-frequency common-mode noise lingering at 20 MHz to 30 MHz on a LISN plot almost always predicts radiated emission failures between 30 MHz and 80 MHz in the 3 m chamber. Fixing the 15 MHz CM hump on the LISN bench eliminates the power-cord antenna excitation before radiated chamber testing begins.

