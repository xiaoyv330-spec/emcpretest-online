---
title: "Pre-Compliance Spectrum Analyzer Baseline Noise Floor & Preamp"
seoTitle: "Pre-Compliance EMC Analyzer Noise Floor & Preamp Setup"
description: "Set up a pre-compliance EMC spectrum analyzer baseline noise floor with LNA margin, DANL checks, and ambient RF subtraction for CISPR 25 and FCC Part 15B."
pubDate: 2026-12-26T09:17:00Z
updatedDate: 2026-12-26T13:50:00Z
authorId: "rf-bench-desk"
category: "Pre-Compliance"
standardRef: "CISPR 25:2021 / 47 CFR 15.109"
customPath: "/diy-precompliance-baseline-noise-floor/"
takeaway: "A bare analyzer at 0 dB attenuation and no preamp sits at 31.5–48.0 dBuV equivalent DANL across 0.15–960 MHz, leaving negative margin against a 24 dBuV/m CISPR 25 Class 5 FM peak target. Adding a 20 dB external LNA with 2.5 dB NF drops the floor to 14.2–25.0 dBuV, recovering roughly 22 dB of usable pre-scan headroom; leaving a 10 dB pad in path pushes the floor back to 41.5–58.0 dBuV and hides sub-30 dBuV spurs."
chartImage: "/charts/diy-precompliance-baseline-noise-floor.webp"
ogImage: "/charts/diy-precompliance-baseline-noise-floor-og.jpg"
chartAlt: "Line chart of spectrum analyzer displayed average noise level versus frequency from 0.15 to 960 MHz on a logarithmic axis. Bare analyzer DANL rises from 31.5 to 48.0 dBuV equivalent; internal plus 20 dB external LNA with 2.5 dB noise figure drops to 14.2 to 25.0 dBuV; over-attenuated 10 dB pad setup rises from 41.5 to 58.0 dBuV. A horizontal 24.0 dBuV/m CISPR 25 Class 5 FM peak floor target is shown."
figcaption: "Displayed Average Noise Level (DANL) comparison at CISPR bandwidths showing how internal 10 dB input attenuation masks sub-30 dBuV spurs unless bypassed with a low-noise preamplifier."
related:
  - "near-field-probe-loop-orientation-guide"
  - "cispr-25-class-5-near-field-probe-buck-converter"
faqs:
  - q: "What DANL margin do I need before trusting a CISPR 25 Class 5 pre-scan?"
    a: "Keep the analyzer noise floor at least 6 dB below the lowest emission you intend to resolve, and at least 10 dB below the regulatory limit. For a 24 dBuV/m FM peak target, that means a displayed floor of 14 dBuV or lower; the 20 dB LNA setup reaches 14.2 dBuV at 150 kHz and 20.1 dBuV at 88 MHz, so verify margin at the highest frequency of interest."
  - q: "How do I check LNA overload before a pre-scan?"
    a: "Inject a known two-tone or CW signal at the expected strongest ambient plus DUT level and watch the 1 dB compression point. Keep the input at least 6 dB below the LNA P1dB, and verify that the analyzer mixer is not compressed by checking that a 10 dB input step produces a 10 dB displayed step within 0.5 dB."
  - q: "When should I subtract ambient RF from a pre-compliance sweep?"
    a: "Only when the ambient floor is at least 6 dB below the DUT emission and stable over the sweep. Measure ambient with the DUT off, then DUT on, and subtract power linearly; if ambient is within 3 dB of the DUT signal, the subtraction uncertainty exceeds 3 dB and the measurement is not usable for pass/fail."
citations:
  - code: "CISPR 25:2021"
    title: "IEC CISPR 25:2021 Vehicles, boats and internal combustion engines - Radio disturbance characteristics - Limits and methods of measurement for the protection of on-board receivers"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/64645"
  - code: "47 CFR Part 15 Subpart B"
    title: "eCFR 47 CFR Part 15 Subpart B - Unintentional Radiators"
    publisher: "U.S. Government Publishing Office"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "NIST TN 1886"
    title: "NIST Technical Note 1886: EMC Measurement Uncertainty"
    publisher: "NIST"
    url: "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf"
  - code: "Interference Technology"
    title: "Classical Shielding Theory vs Near-Field Measurements"
    publisher: "Interference Technology"
    url: "https://interferencetechnology.com/classical-shielding-theory-vs-near-field-measurements/"
---

## Why the Baseline Noise Floor Decides the Pre-Scan

A pre-compliance sweep is only as good as the noise floor under it. If the analyzer's displayed average noise level (DANL) sits above the emission you are trying to catch, the sweep reports a clean spectrum while the product radiates a marginal spur. For CISPR 25 Class 5 and FCC Part 15B work, the practical rule is simple: keep the analyzer floor at least 6 dB below the lowest emission you need to resolve, and at least 10 dB below the regulatory limit. At 24 dBuV/m equivalent for the CISPR 25 Class 5 FM peak target, that means a displayed floor of 14 dBuV or lower before you trust the trace.

The baseline depends on three settings that are easy to leave in the wrong state: input attenuation, preamplifier state, and resolution bandwidth. A typical bench analyzer with 0 dB attenuation, no preamp, and CISPR 9 kHz / 120 kHz bandwidths shows 31.5 dBuV at 150 kHz, 34.5 dBuV at 5 MHz, 41.2 dBuV at 30 MHz, 44.1 dBuV at 216 MHz, and 48.0 dBuV at 960 MHz. Those numbers are above the 24 dBuV/m target across the entire band, so a bare analyzer cannot prove compliance at Class 5 levels. Adding a 20 dB external LNA with a 2.5 dB noise figure drops the floor to 14.2 dBuV at 150 kHz, 16.0 dBuV at 5 MHz, 19.5 dBuV at 30 MHz, 21.3 dBuV at 216 MHz, and 25.0 dBuV at 960 MHz. That is roughly 22 dB of margin gain at the low end and 23 dB at 960 MHz, which is the difference between seeing a spur and missing it.

Leaving a 10 dB pad in the path reverses the gain. The over-attenuated setup reads 41.5 dBuV at 150 kHz, 44.5 dBuV at 5 MHz, 51.2 dBuV at 30 MHz, 54.1 dBuV at 216 MHz, and 58.0 dBuV at 960 MHz. Any emission below 30 dBuV is buried. This is the most common setup error in pre-compliance: the operator enables the internal 10 dB attenuator to protect the mixer from a nearby broadcast transmitter, then forgets to remove it for the low-level scan.

<figure class="eng-svg-box">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" role="img" aria-label="Pre-compliance spectrum analyzer baseline setup diagram showing DUT, LNA, attenuator, analyzer, and noise floor margin">
  <rect x="0" y="0" width="820" height="320" fill="#ffffff"/>
  <text x="20" y="28" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0f172a">Pre-Compliance Baseline Chain: DUT to Analyzer</text>
  <rect x="30" y="70" width="120" height="70" rx="6" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
  <text x="90" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a">DUT / Harness</text>
  <text x="90" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">near-field or LISN</text>
  <line x1="150" y1="105" x2="210" y2="105" stroke="#0f172a" stroke-width="2" marker-end="url(#arrow)"/>
  <rect x="210" y="70" width="130" height="70" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="275" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a">External LNA</text>
  <text x="275" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">20 dB, NF 2.5 dB</text>
  <line x1="340" y1="105" x2="400" y2="105" stroke="#0f172a" stroke-width="2" marker-end="url(#arrow)"/>
  <rect x="400" y="70" width="130" height="70" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="465" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a">Input Atten</text>
  <text x="465" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">0 dB for low scan</text>
  <line x1="530" y1="105" x2="590" y2="105" stroke="#0f172a" stroke-width="2" marker-end="url(#arrow)"/>
  <rect x="590" y="70" width="190" height="70" rx="6" fill="#dcfce7" stroke="#166534" stroke-width="2"/>
  <text x="685" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a">Spectrum Analyzer</text>
  <text x="685" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#334155">9 kHz / 120 kHz RBW</text>
  <line x1="90" y1="170" x2="90" y2="230" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="275" y1="170" x2="275" y2="230" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="465" y1="170" x2="465" y2="230" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="685" y1="170" x2="685" y2="230" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="30" y="230" width="750" height="60" rx="6" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="45" y="252" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">Margin check: displayed DANL must be at least 6 dB below lowest emission and 10 dB below limit.</text>
  <text x="45" y="274" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">20 dB LNA gives 14.2-25.0 dBuV floor; 10 dB pad gives 41.5-58.0 dBuV and hides sub-30 dBuV spurs.</text>
  <defs>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#0f172a"/>
    </marker>
  </defs>
</svg>
<figcaption>Baseline signal chain for a pre-compliance sweep. The external LNA sets the noise floor; the input attenuator must be 0 dB for low-level scans, and the analyzer RBW must match the CISPR band.</figcaption>
</figure>

## Setting the Analyzer for a Valid DANL Baseline

Start with the analyzer in manual mode, not auto. Set input attenuation to 0 dB, preamp off, and RBW to 9 kHz below 30 MHz and 120 kHz from 30 MHz to 1 GHz. Use a peak detector for the initial ambient survey and an average detector for the DANL check. The displayed average noise level is the trace with no input signal, averaged over at least 20 sweeps. Record it at the band edges and at the frequencies where the DUT has known clocks or switching harmonics.

The DANL scales with RBW: a 10 dB reduction in RBW lowers the noise floor by 10 dB, but it also slows the sweep. For pre-compliance, 9 kHz and 120 kHz are the CISPR bandwidths; do not use 1 kHz to make the floor look better unless you are doing a diagnostic zoom. The noise floor also rises with frequency because the analyzer's front-end gain rolls off and the mixer conversion loss increases. That is why the bare analyzer climbs from 31.5 dBuV at 150 kHz to 48.0 dBuV at 960 MHz.

If the analyzer has an internal preamp, verify its gain and noise figure before relying on it. Many internal preamps are 20 dB with a 5–7 dB noise figure, which is worse than a good external LNA. The external LNA should be placed as close to the DUT or LISN as practical, with short, low-loss coax. Every 1 dB of cable loss before the LNA adds directly to the system noise figure. A 3 dB loss before a 2.5 dB NF LNA raises the effective NF to about 5.3 dB, which costs 2.8 dB of margin.

### Attenuation and Compression Checks

The 0 dB attenuation setting is only safe if the strongest signal at the analyzer input is below the mixer's 1 dB compression point. For a typical bench analyzer, the mixer P1dB is around +10 dBm to +15 dBm. A nearby FM broadcast station can easily produce -20 dBm at the antenna, which is safe, but a close-field probe on a switching converter can produce 0 dBm or more. Check the compression point with a two-tone test or a step attenuator: inject a CW signal at the expected maximum level, then reduce it by 10 dB and confirm the displayed level drops by 10 dB ±0.5 dB. If it does not, add attenuation or move the probe.

The LNA has its own compression point. A 20 dB LNA with a +10 dBm output P1dB will compress when the input reaches -10 dBm. Keep the LNA input at least 6 dB below that, or -16 dBm. If the DUT emits a strong carrier, use a bandpass filter or a higher-P1dB LNA for that band. Do not simply add a pad after the LNA; that reduces the signal but does not fix the LNA compression.

## LNA Margin and the 22 dB Gain

The 20 dB LNA with 2.5 dB NF improves the system noise figure from the analyzer's own NF (typically 15–20 dB) to about 2.8 dB, including 0.3 dB of cable loss. The resulting DANL is 14.2 dBuV at 150 kHz and 25.0 dBuV at 960 MHz. Against the 24 dBuV/m CISPR 25 Class 5 FM peak target, the margin is 9.8 dB at 150 kHz and -1.0 dB at 960 MHz. That means the LNA setup is adequate for the FM band and below, but at 960 MHz the floor is still above the target. For cellular and GNSS bands, use a higher-gain LNA or a narrower RBW, or accept that the pre-scan is limited to emissions above 25 dBuV.

The margin gain is not uniform. The bare analyzer floor rises 16.5 dB from 150 kHz to 960 MHz, while the LNA floor rises 10.8 dB. The LNA flattens the response because its gain compensates for the analyzer's roll-off. The net improvement is 17.3 dB at 150 kHz and 23.0 dB at 960 MHz. The 22 dB figure is a mid-band average; always check the margin at the highest frequency of interest.

<div class="emc-data-wrap">
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>
<table>
<thead>
<tr><th>Frequency (MHz)</th><th>Bare Analyzer DANL (dBuV)</th><th>20 dB LNA DANL (dBuV)</th><th>10 dB Pad DANL (dBuV)</th><th>Margin vs 24 dBuV/m Target (LNA)</th></tr>
</thead>
<tbody>
<tr><td>0.15</td><td>31.5</td><td>14.2</td><td>41.5</td><td>+9.8 dB</td></tr>
<tr><td>0.5</td><td>32.8</td><td>14.8</td><td>42.8</td><td>+9.2 dB</td></tr>
<tr><td>1.8</td><td>34.0</td><td>15.6</td><td>44.0</td><td>+8.4 dB</td></tr>
<tr><td>5.0</td><td>34.5</td><td>16.0</td><td>44.5</td><td>+8.0 dB</td></tr>
<tr><td>15.0</td><td>35.1</td><td>16.8</td><td>45.1</td><td>+7.2 dB</td></tr>
<tr><td>30.0</td><td>41.2</td><td>19.5</td><td>51.2</td><td>+4.5 dB</td></tr>
<tr><td>88.0</td><td>42.6</td><td>20.1</td><td>52.6</td><td>+3.9 dB</td></tr>
<tr><td>216.0</td><td>44.1</td><td>21.3</td><td>54.1</td><td>+2.7 dB</td></tr>
<tr><td>470.0</td><td>45.8</td><td>22.8</td><td>55.8</td><td>+1.2 dB</td></tr>
<tr><td>960.0</td><td>48.0</td><td>25.0</td><td>58.0</td><td>-1.0 dB</td></tr>
</tbody>
</table>
</div>

## Ambient RF Subtraction Checklist

Ambient RF is the signal that enters the antenna or probe when the DUT is off. It sets the true floor of the measurement. Before subtracting, verify that the ambient is stable: repeat the ambient sweep three times and check that the peak levels vary by less than 1 dB. If the ambient varies by more than 3 dB, the subtraction will add uncertainty.

Use this sequence:

1. Connect the antenna or probe to the analyzer through the LNA and 0 dB attenuator. Terminate the DUT port or turn the DUT off.
2. Sweep the band with the same RBW, detector, and sweep time you will use for the DUT. Save the trace as Ambient.
3. Turn the DUT on and sweep again. Save the trace as DUT+Ambient.
4. Subtract in linear power: P_DUT = 10*log10(10^(P_DUT+Ambient/10) - 10^(P_Ambient/10)). Do not subtract in dB.
5. Check the subtraction validity: if P_DUT+Ambient is less than 6 dB above P_Ambient, the result is uncertain by more than 1 dB. If it is less than 3 dB above, the result is not usable for pass/fail.

For CISPR 25, the ambient check is especially important in the FM band (76–108 MHz) and the AM band (0.15–30 MHz), where broadcast signals can be 20–40 dB above the DUT emission. Use a notch filter or a shielded enclosure if the ambient cannot be reduced. The [CISPR 25 Class 5 Buck Converter Troubleshooting](/notes/cispr-25-class-5-near-field-probe-buck-converter/) note shows how to separate ambient from converter harmonics with a near-field probe.

## Pass/Fail Gates and Troubleshooting

Use these gates before accepting a pre-scan:

- **DANL gate:** displayed floor at least 6 dB below the lowest emission of interest and 10 dB below the limit. Fail if the floor is within 3 dB of the limit.
- **Compression gate:** 10 dB input step produces 10 dB displayed step within 0.5 dB. Fail if the step is less than 9 dB.
- **Ambient gate:** ambient at least 6 dB below the DUT emission. Fail if ambient is within 3 dB.
- **RBW gate:** 9 kHz below 30 MHz and 120 kHz above 30 MHz. Fail if RBW is narrower than CISPR without a documented diagnostic reason.
- **LNA NF gate:** system NF within 1 dB of the LNA NF plus cable loss. Fail if cable loss before the LNA exceeds 1 dB.

If the DANL gate fails, check the attenuator first. A 10 dB pad adds 10 dB to the floor. If the compression gate fails, add attenuation or a filter before the LNA. If the ambient gate fails, move the antenna, use a shielded enclosure, or subtract with the linear method and document the uncertainty. The [FCC Part 15B Radiated Emissions 30-230 MHz](/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/) note covers clock harmonic identification once the baseline is clean.

For conducted emissions below 30 MHz, the LISN impedance and the analyzer floor interact. The [LISN Impedance Stabilization (150 kHz-30 MHz)](/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/) note explains how to verify the LISN before trusting the baseline. The [NIST TN 1886 EMC Measurement Uncertainty](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf) provides the uncertainty budget for ambient subtraction and receiver noise. The [IEC CISPR 25:2021](https://webstore.iec.ch/en/publication/64645) standard defines the limits and bandwidths; the [eCFR 47 CFR Part 15 Subpart B](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) defines the FCC Class B limits. For near-field probe orientation, see the [Near-Field Loop Probe Orientation Guide](/notes/near-field-probe-loop-orientation-guide/). The [Interference Technology](https://interferencetechnology.com/classical-shielding-theory-vs-near-field-measurements/) article explains why near-field measurements can differ from far-field limits.

## Final Setup Checklist

Before the first sweep, confirm: 0 dB input attenuation, external LNA powered and terminated, 9 kHz/120 kHz RBW, peak detector for survey, average detector for DANL, ambient trace saved, and compression check passed. Record the DANL at 150 kHz, 30 MHz, 88 MHz, 216 MHz, and 960 MHz. If the floor is above 14 dBuV at 150 kHz or above 25 dBuV at 960 MHz, the setup is not ready for Class 5 pre-compliance. Fix the chain before chasing the DUT.
