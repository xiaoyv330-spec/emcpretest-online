---
title: "Spectrum Analyzer RBW, Peak vs Quasi-Peak Detector Dwell Margins in"
seoTitle: "Quasi-Peak vs Peak Detector EMC RBW Dwell Margins"
description: "Quantify quasi-peak vs peak detector offsets, CISPR 9 kHz/120 kHz RBW dwell margins, and sweep-time errors for reliable EMC pre-compliance scans."
pubDate: 2027-02-20T09:28:44Z
updatedDate: 2027-02-20T09:28:44Z
authorId: "rf-bench-desk"
category: "Pre-Compliance"
standardRef: "CISPR 16-1-1 / 47 CFR 15"
takeaway: "Peak detection overstates impulsive emissions by up to 14.2 dB at 10 Hz PRF in CISPR Band C/D (120 kHz RBW) and 11.5 dB in Band B (9 kHz RBW). Apply a +6 dB peak guardband for CW clock lines, but verify dwell time so the analyzer actually charges the quasi-peak detector before declaring margin."
chartImage: "/charts/spectrum-analyzer-rbw-quasi-peak-detector-emc-prescan.webp"
ogImage: "/charts/spectrum-analyzer-rbw-quasi-peak-detector-emc-prescan-og.jpg"
chartAlt: "Line chart of peak minus quasi-peak reading delta in decibels versus impulse repetition rate from 10 Hz to 10 kHz on a logarithmic axis. CISPR Band C/D 120 kHz RBW curve falls from 14.2 dB at 10 Hz to 0.1 dB at 10 kHz; CISPR Band B 9 kHz RBW curve falls from 11.5 dB to 0.0 dB; a dashed uncalibrated CW line stays at 0 dB. A horizontal threshold marks the +6 dB pre-scan guardband floor."
figcaption: "Theoretical CISPR quasi-peak weighting offset relative to positive-peak detection across pulse repetition frequencies from 10 Hz to 10 kHz, illustrating zero credit for continuous-wave clock lines."
related:
  - "near-field-probe-loop-orientation-guide"
  - "cispr-25-class-5-near-field-probe-buck-converter"
faqs:
  - q: "What RBW should I use for CISPR Band B and Band C/D pre-scans?"
    a: "Use 9 kHz RBW for CISPR Band B (150 kHz to 30 MHz) and 120 kHz RBW for Band C/D (30 MHz to 1 GHz). These match the CISPR 16-1-1 reference bandwidths and keep the quasi-peak weighting curves valid."
  - q: "How much peak-to-quasi-peak offset should I budget for a 100 Hz pulse train?"
    a: "At 100 Hz PRF, the plotted offset is 5.9 dB for 120 kHz RBW Band C/D and 4.1 dB for 9 kHz RBW Band B. A +6 dB peak guardband covers both cases with margin."
  - q: "Why does my peak scan pass but the compliance lab fail on quasi-peak?"
    a: "Most often the pre-scan sweep time was too short to charge the quasi-peak detector, or the RBW was wider than the CISPR reference. Check dwell time per frequency bin and confirm 9 kHz or 120 kHz RBW before trusting the margin."
citations:
  - code: "CISPR 32:2015"
    title: "IEC CISPR 32:2015 Multimedia Emissions"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/22046"
  - code: "47 CFR Part 15 Subpart B"
    title: "eCFR 47 CFR Part 15 Subpart B"
    publisher: "U.S. Government Publishing Office"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "NIST TN 1886"
    title: "NIST TN 1886 EMC Measurement Uncertainty"
    publisher: "NIST"
    url: "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf"
  - code: "IEEE EMC Society"
    title: "IEEE EMC Society Portal"
    publisher: "IEEE EMC Society"
    url: "https://emcs.org/"
---

## Why Peak vs Quasi-Peak Margins Break Pre-Scans

A peak detector answers a simple question: what is the largest envelope voltage in the resolution bandwidth during the sweep? A quasi-peak detector answers a harder one: how much would a weighted, charge-and-discharge network respond to that pulse train? For continuous-wave clock harmonics the two readings converge. For low-repetition-rate switching transients they diverge by more than 10 dB. That gap is the single largest source of false confidence in EMC pre-compliance.

The governing references are [IEC CISPR 32:2015](https://webstore.iec.ch/en/publication/22046) for multimedia emissions and [47 CFR Part 15 Subpart B](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) for U.S. unintentional radiators. Both rely on CISPR 16-1-1 detector weighting and reference bandwidths: 9 kHz in Band B (150 kHz to 30 MHz) and 120 kHz in Bands C/D (30 MHz to 1 GHz). The quasi-peak detector is specified with a 1 ms charge time constant and discharge time constants of 160 ms in Band B and 550 ms in Band C/D. Those time constants define the weighting curve, and they also define the minimum dwell time your analyzer must spend at each frequency before the reading is valid.

## RBW Selection and the Reference Bandwidth Trap

RBW is not a cosmetic setting. It sets the noise floor, the pulse envelope width, and whether the quasi-peak weighting curve applies at all. A 120 kHz RBW in Band B widens the noise floor by 10log10(120/9) = 11.3 dB and changes how a narrow pulse is integrated. A 9 kHz RBW in Band C/D under-reads broadband impulsive noise and can hide a failing harmonic.

Use the CISPR reference bandwidths for any pre-scan that will be compared to a compliance limit:

- Band B, 150 kHz to 30 MHz: 9 kHz RBW, quasi-peak detector for final judgment, peak for fast survey.
- Band C/D, 30 MHz to 1 GHz: 120 kHz RBW, quasi-peak detector for final judgment, peak for fast survey.
- Above 1 GHz: 1 MHz RBW per CISPR 16-1-1, with average and peak detectors depending on the product standard.

If your analyzer offers a 200 Hz or 1 kHz RBW, those are useful for diagnostic separation of narrowband clocks from broadband switching noise, but they are not compliance bandwidths. Log them as diagnostic traces, not pass/fail evidence.

## Peak-to-Quasi-Peak Offset vs Pulse Repetition Frequency

The offset between peak and quasi-peak depends on pulse repetition frequency (PRF), pulse width, and the detector time constants. For a train of impulses whose spacing is long compared with the charge time, the quasi-peak output settles to a weighted average that falls as PRF drops. The plotted curves below use the CISPR time constants and show the theoretical peak-minus-quasi-peak delta from 10 Hz to 10 kHz.

<div class="emc-data-wrap">
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>
<table>
<thead>
<tr><th>PRF (Hz)</th><th>Band C/D 120 kHz RBW delta (dB)</th><th>Band B 9 kHz RBW delta (dB)</th><th>CW / clock harmonic delta (dB)</th></tr>
</thead>
<tbody>
<tr><td>10</td><td>14.2</td><td>11.5</td><td>0.0</td></tr>
<tr><td>20</td><td>11.4</td><td>8.9</td><td>0.0</td></tr>
<tr><td>50</td><td>8.2</td><td>6.0</td><td>0.0</td></tr>
<tr><td>100</td><td>5.9</td><td>4.1</td><td>0.0</td></tr>
<tr><td>200</td><td>4.1</td><td>2.7</td><td>0.0</td></tr>
<tr><td>500</td><td>2.4</td><td>1.4</td><td>0.0</td></tr>
<tr><td>1000</td><td>1.5</td><td>0.8</td><td>0.0</td></tr>
<tr><td>5000</td><td>0.4</td><td>0.2</td><td>0.0</td></tr>
<tr><td>10000</td><td>0.1</td><td>0.0</td><td>0.0</td></tr>
</tbody>
</table>
</div>

At 10 Hz PRF the Band C/D offset reaches 14.2 dB; at 100 Hz it is still 5.9 dB. Band B is slightly less severe because its shorter 160 ms discharge time constant recovers faster, but it still shows 11.5 dB at 10 Hz and 4.1 dB at 100 Hz. The dashed CW line stays at 0.0 dB across the entire range: a continuous clock harmonic gets no quasi-peak credit. That is why a +6 dB peak guardband is a safe pre-scan rule for CW lines but not a substitute for quasi-peak measurement on impulsive noise.

<figure class="eng-svg-box">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" role="img" aria-label="Peak minus quasi-peak delta versus pulse repetition frequency for CISPR Band B and Band C/D, with a +6 dB guardband threshold">
<rect x="0" y="0" width="820" height="320" fill="#ffffff"/>
<line x1="80" y1="260" x2="760" y2="260" stroke="#0f172a" stroke-width="1.5"/>
<line x1="80" y1="40" x2="80" y2="260" stroke="#0f172a" stroke-width="1.5"/>
<text x="420" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a">Impulse Repetition Rate (Hz, log scale)</text>
<text x="24" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0f172a" transform="rotate(-90 24 150)">Peak - Quasi-Peak Delta (dB)</text>
<line x1="80" y1="180" x2="760" y2="180" stroke="#b45309" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="764" y="176" font-family="Arial, sans-serif" font-size="11" fill="#b45309">+6 dB guardband</text>
<text x="90" y="52" font-family="Arial, sans-serif" font-size="11" fill="#0f172a">15 dB</text>
<text x="90" y="258" font-family="Arial, sans-serif" font-size="11" fill="#0f172a">0 dB</text>
<text x="80" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">10</text>
<text x="170" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">20</text>
<text x="260" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">50</text>
<text x="350" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">100</text>
<text x="440" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">200</text>
<text x="530" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">500</text>
<text x="620" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">1k</text>
<text x="700" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">5k</text>
<text x="760" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">10k</text>
<polyline points="80,52 170,88 260,131 350,162 440,186 530,209 620,220 700,234 760,238" fill="none" stroke="#1d4ed8" stroke-width="2.5"/>
<polyline points="80,76 170,110 260,160 350,186 440,204 530,220 620,228 700,236 760,240" fill="none" stroke="#047857" stroke-width="2.5"/>
<line x1="80" y1="240" x2="760" y2="240" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/>
<rect x="500" y="42" width="250" height="58" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
<line x1="510" y1="56" x2="540" y2="56" stroke="#1d4ed8" stroke-width="2.5"/>
<text x="548" y="60" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">Band C/D 120 kHz RBW</text>
<line x1="510" y1="72" x2="540" y2="72" stroke="#047857" stroke-width="2.5"/>
<text x="548" y="76" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">Band B 9 kHz RBW</text>
<line x1="510" y1="88" x2="540" y2="88" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/>
<text x="548" y="92" font-family="Arial, sans-serif" font-size="10" fill="#0f172a">CW / clock harmonic</text>
</svg>
<figcaption>Theoretical CISPR quasi-peak weighting offset relative to positive-peak detection across pulse repetition frequencies from 10 Hz to 10 kHz, illustrating zero credit for continuous-wave clock lines.</figcaption>
</figure>

## Sweep Time and Dwell: The Hidden Pre-Compliance Error

A quasi-peak detector is a physical charge-and-discharge network. It needs time to charge to the pulse envelope and time to decay between pulses. If the analyzer sweeps past a frequency bin faster than the detector can respond, the displayed quasi-peak value is too low. That is a false pass.

The minimum dwell per frequency bin is set by the charge time constant and the required settling accuracy. For a first-order charge with tau = 1 ms, reaching 95% of final value takes about 3 tau = 3 ms; reaching 99% takes about 4.6 tau = 4.6 ms. Add the discharge recovery between pulses and a practical minimum dwell of 10 ms to 20 ms per bin is a reasonable starting point for Band B and Band C/D quasi-peak pre-scans. For a 30 MHz span with 9 kHz RBW, the number of bins is roughly span/RBW = 30 MHz / 9 kHz = 3333 bins. At 20 ms per bin that is 66.7 seconds of dwell alone, before overhead. A 1-second sweep cannot possibly produce valid quasi-peak data across that span.

Use this gate before trusting a quasi-peak trace:

1. Compute bins = span / RBW.
2. Compute minimum sweep time = bins x dwell_per_bin.
3. Compare to the analyzer sweep time setting. If sweep time is shorter, the quasi-peak reading is invalid.
4. For peak pre-scans, sweep time can be much shorter, but the +6 dB guardband still applies to CW lines and the PRF-dependent offset applies to impulsive noise.

## Worked Shop-Floor Calculation: Dwell, Sweep Time, and Margin

A 48 V telecom rectifier is being pre-scanned for CISPR 32 Class B conducted emissions on Band B (150 kHz to 30 MHz). The analyzer is set to 9 kHz RBW, 30 MHz span, 3333 bins, and a 2 s sweep. The peak trace shows a 100 Hz burst-mode switching transient at 1.2 MHz reading 58 dBuV against a 56 dBuV quasi-peak limit. The naive conclusion is a 2 dB failure. The correct conclusion depends on dwell.

With a 2 s sweep, dwell per bin is 2 s / 3333 = 0.6 ms. That is less than one charge time constant (1 ms), so the quasi-peak detector reaches only about 1 - exp(-0.6) = 45% of the pulse envelope, or roughly -6.9 dB of the true quasi-peak value. The displayed quasi-peak trace would under-read by nearly 7 dB and could show a false pass. To reach 99% charge, dwell must be at least 4.6 ms; to also allow discharge recovery between 100 Hz pulses (10 ms period), use 20 ms per bin. The required sweep time is then 3333 x 20 ms = 66.7 s. If the analyzer cannot sweep that slowly, narrow the span to the 1.2 MHz emission plus 100 kHz and re-measure: 100 kHz / 9 kHz = 12 bins, and 12 x 20 ms = 0.24 s, which is practical.

Now apply the PRF offset. At 100 Hz, the Band B peak-to-quasi-peak delta is 4.1 dB. The expected quasi-peak reading is 58 - 4.1 = 53.9 dBuV, which is 2.1 dB below the 56 dBuV limit. The emission passes, but only if the dwell is valid. If the same emission were a CW clock harmonic, the delta would be 0.0 dB and the reading would be 58 dBuV, a 2 dB failure. The classification step is therefore not optional.

A second check uses the +6 dB guardband. Peak + 6 dB = 64 dBuV, which exceeds the limit by 8 dB. That flags the line for investigation but does not prove failure, because the guardband is conservative for impulsive noise. The dwell-compliant quasi-peak measurement on the narrow span is the deciding evidence.

## Edge-Case Failure Diagnosis and Parameter Sensitivity

Three edge cases account for most disagreements between a bench pre-scan and an accredited lab.

**Case 1: Sweep too fast, detector never charges.** Symptom: quasi-peak trace sits 5 to 10 dB below the peak trace even on CW clock lines. Diagnosis: compute dwell per bin as sweep time divided by (span/RBW). If dwell is below 4.6 ms, the quasi-peak reading is a lower bound, not a measurement. Fix: reduce span, increase sweep time, or use a stepped frequency list with explicit dwell.

**Case 2: Wrong RBW changes the pulse envelope.** Symptom: a 120 kHz RBW trace in Band B reads 8 to 11 dB higher than a 9 kHz trace on broadband noise but nearly the same on a narrow clock. Diagnosis: the noise floor scales as 10log10(RBW ratio), so 120 kHz vs 9 kHz is 11.3 dB. Fix: always use the CISPR reference RBW for pass/fail; keep narrow RBWs for diagnostics only.

**Case 3: PRF estimate wrong because of burst mode.** Symptom: the emission looks like 1 kHz PRF in a short capture but the lab reports a much larger peak-to-quasi-peak offset. Diagnosis: burst-mode supplies repeat at the burst rate, not the switching rate. Measure the burst repetition period on a long time-domain capture, not the switching period. Fix: use the burst PRF in the offset table and add margin for burst-to-burst amplitude variation.

Parameter sensitivity matters as much as the nominal calculation. A 10% error in dwell time near the 4.6 ms threshold changes the charge fraction by about 0.5 dB. A 20% error in PRF estimate near 100 Hz changes the offset by roughly 1.5 dB. Analyzer RBW accuracy of ±10% changes the noise floor by about 0.4 dB. These tolerances are small individually but stack: a 2 dB margin can be consumed by dwell error, PRF misclassification, and RBW tolerance together. That is why a 6 dB guardband is a screening rule, not a pass criterion, and why any emission within 6 dB of the limit should be re-measured with a dwell-compliant quasi-peak scan.

## Diagnostic Workflow and Pass/Fail Gates

Start with a fast peak scan using the correct CISPR RBW. Mark every emission within 10 dB of the limit. For each marked emission, classify it as CW-like (clock harmonic, stable narrowband) or impulsive (switching transient, low PRF). For CW-like lines, apply the +6 dB guardband and compare peak + 6 dB to the limit. For impulsive lines, estimate PRF from the time-domain or from the harmonic spacing, then read the offset from the table above. If peak minus offset is still above the limit, you have a real failure. If it is below, run a dwell-compliant quasi-peak scan on that narrow span to confirm.

A practical triage sequence for a buck converter or switching supply is to first identify the switching frequency and its harmonics with a near-field probe; the [near-field loop probe orientation guide](/notes/near-field-probe-loop-orientation-guide/) covers probe placement, and the [CISPR 25 Class 5 buck converter troubleshooting note](/notes/cispr-25-class-5-near-field-probe-buck-converter/) shows how low-PRF switching transients map onto the quasi-peak weighting curve. For radiated clock harmonics in the 30-230 MHz range, the [FCC Part 15B radiated emissions note](/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/) gives the harmonic spacing math that lets you estimate PRF directly from the spectrum.

Measurement uncertainty still applies. [NIST TN 1886](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf) documents the uncertainty budget for EMC measurements, and the [IEEE EMC Society](https://emcs.org/) maintains the reference material behind CISPR 16-1-1 detector specifications. A 6 dB guardband is not a substitute for a calibrated quasi-peak measurement when the margin is tight; it is a screening rule that keeps you from wasting lab time on emissions that cannot fail.

## Bottom Line

Peak detection is fast and useful, but it overstates impulsive emissions by up to 14.2 dB at 10 Hz PRF in Band C/D and 11.5 dB in Band B. Use 9 kHz RBW in Band B and 120 kHz RBW in Band C/D, apply a +6 dB peak guardband for CW clock lines, and verify that your sweep time gives at least 10-20 ms dwell per bin before trusting any quasi-peak reading. If the dwell is short, the quasi-peak trace is not evidence; it is a lower bound.
