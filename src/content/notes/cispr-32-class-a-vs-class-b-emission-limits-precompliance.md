---
title: "CISPR 32 Class A vs Class B Limits: Radiated & Conducted"
seoTitle: "CISPR 32 Class A vs Class B Limits: Pre-Compliance"
description: "Compare CISPR 32 Class A vs Class B radiated and conducted limits, 3 m vs 10 m distance correction, above-1 GHz rules, and EN 55032/FCC equivalence for bench pre-compliance."
pubDate: 2027-01-31T08:19:14Z
updatedDate: 2027-01-31T08:19:14Z
authorId: "rf-bench-desk"
category: "Pre-Compliance"
standardRef: "CISPR 32:2015 / AMD1:2019"
takeaway: "Class B residential limits are 10 dB stricter than Class A from 30 MHz to 1 GHz and 6 dB stricter above 1 GHz; at 3 m, the 30–230 MHz Class B quasi-peak ceiling is 40 dBµV/m versus 50 dBµV/m for Class A. Scale 10 m limits to 3 m with 20·log10(10/3) = +10.46 dB and pre-scan 6 dB below the target line to absorb chamber and receiver uncertainty."
chartImage: "/charts/cispr-32-class-a-vs-class-b-emission-limits-precompliance.webp"
ogImage: "/charts/cispr-32-class-a-vs-class-b-emission-limits-precompliance-og.jpg"
chartAlt: "Line chart of CISPR 32 radiated quasi-peak limits scaled to 3 m from 30 MHz to 6 GHz. Class A runs at 50 dBµV/m from 30 to 230 MHz, 57 dBµV/m from 230 MHz to 1 GHz, 56 dBµV/m at 1.5 GHz, and 60 dBµV/m at 3 and 6 GHz. Class B runs at 40, 47, 50, and 54 dBµV/m over the same bands. A dashed pre-scan target sits 6 dB below Class B."
figcaption: "Radiated disturbance limit lines (dBµV/m scaled using 20*log10(10/3) = +10.46 dB where 10 m limits apply) across 30 MHz to 6 GHz comparing Class A commercial vs Class B residential thresholds."
related:
  - "near-field-probe-loop-orientation-guide"
  - "cispr-25-class-5-near-field-probe-buck-converter"
faqs:
  - q: "What is the numeric difference between CISPR 32 Class A and Class B radiated limits?"
    a: "Class B is 10 dB stricter than Class A from 30 MHz to 1 GHz (40 vs 50 dBµV/m at 3 m from 30–230 MHz; 47 vs 57 dBµV/m from 230 MHz–1 GHz) and 6 dB stricter above 1 GHz (54 vs 60 dBµV/m at 3 m from 1–6 GHz)."
  - q: "How do I convert a 10 m CISPR 32 limit to a 3 m chamber measurement?"
    a: "Add 20·log10(10/3) = +10.46 dB to the 10 m limit to obtain the equivalent 3 m limit under far-field inverse-distance scaling. For example, a 30 dBµV/m limit at 10 m becomes 40.46 dBµV/m at 3 m."
  - q: "Is EN 55032 equivalent to FCC Part 15 Subpart B?"
    a: "Not identically. EN 55032 Class B and FCC Part 15B Class B share the same 3 m quasi-peak ceilings from 30 MHz to 1 GHz (40 dBµV/m from 30–88 MHz, 43.5 dBµV/m from 88–216 MHz, 46 dBµV/m from 216–960 MHz, and 54 dBµV/m above 960 MHz), but FCC Part 15B has no Class A radiated tier and differs in conducted and above-1 GHz details."
citations:
  - code: "CISPR 32:2015"
    title: "IEC CISPR 32:2015 Multimedia Emissions"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/22046"
  - code: "CISPR 32:2015/AMD1:2019"
    title: "IEC CISPR 32:2015/AMD1:2019"
    publisher: "IEC"
    url: "https://webstore.iec.ch/en/publication/30056"
  - code: "47 CFR Part 15 Subpart B"
    title: "eCFR 47 CFR Part 15 Subpart B"
    publisher: "U.S. Government Publishing Office"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
  - code: "NIST TN 1886"
    title: "NIST TN 1886 EMC Measurement Uncertainty"
    publisher: "NIST"
    url: "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf"
---

## CISPR 32 Class A vs Class B: the 10 dB decision that sets your bench target

CISPR 32 is the multimedia equipment emissions standard that replaced CISPR 13 and CISPR 22. The first decision on a pre-compliance bench is not which antenna to use; it is whether the product is Class A (commercial, industrial, or business environment) or Class B (residential, domestic, or light-industrial environment). That single choice moves the radiated limit line by 10 dB from 30 MHz to 1 GHz and by 6 dB above 1 GHz. On a 3 m chamber sweep, the Class B quasi-peak ceiling is 40 dBµV/m from 30 to 230 MHz, while Class A is 50 dBµV/m over the same band. A board that passes Class A with 6 dB margin will fail Class B by 4 dB before any measurement uncertainty is applied.

The current baseline is [IEC CISPR 32:2015 Multimedia Emissions](https://webstore.iec.ch/en/publication/22046), with the 2019 amendment published as [IEC CISPR 32:2015/AMD1:2019](https://webstore.iec.ch/en/publication/30056). Use the amendment text when checking above-1 GHz limits, measurement distance rules, and the Class A/B applicability notes. For North American projects, compare the same product against [eCFR 47 CFR Part 15 Subpart B](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15); the two regimes overlap in the 30 MHz to 1 GHz radiated band but are not interchangeable in every band.

## Radiated limits at 3 m: exact numbers and band breaks

The chart above plots the CISPR 32 radiated quasi-peak limits scaled to 3 m. The Class A series is 50 dBµV/m from 30 to 230 MHz, 57 dBµV/m from 230 MHz to 1 GHz, 56 dBµV/m at 1.5 GHz, and 60 dBµV/m at 3 and 6 GHz. The Class B series is 40 dBµV/m from 30 to 230 MHz, 47 dBµV/m from 230 MHz to 1 GHz, 50 dBµV/m at 1.5 GHz, and 54 dBµV/m at 3 and 6 GHz. The dashed line is a bench pre-scan target set 6 dB below Class B: 34, 41, 44, and 48 dBµV/m at the same breakpoints.

<div class="emc-data-wrap"><p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p><table><thead><tr><th>Frequency band</th><th>Class A @ 3 m (dBµV/m)</th><th>Class B @ 3 m (dBµV/m)</th><th>Class A − Class B</th><th>Pre-scan target @ 3 m (dBµV/m)</th></tr></thead><tbody><tr><td>30–230 MHz</td><td>50</td><td>40</td><td>10 dB</td><td>34</td></tr><tr><td>230–1000 MHz</td><td>57</td><td>47</td><td>10 dB</td><td>41</td></tr><tr><td>1–3 GHz</td><td>60</td><td>54</td><td>6 dB</td><td>48</td></tr><tr><td>3–6 GHz</td><td>60</td><td>54</td><td>6 dB</td><td>48</td></tr></tbody></table></div>

The 1.5 GHz point in the plotted series is 56 dBµV/m for Class A and 50 dBµV/m for Class B. Treat it as a transition marker between the 1 GHz and 3 GHz plateaus, not as a separate narrowband notch. In practice, the 1–3 GHz and 3–6 GHz plateaus are the ones that drive absorber loading, antenna height scans, and cable routing above 1 GHz.

## 3 m vs 10 m distance correction

CISPR 32 radiated limits are written at a reference distance, commonly 10 m for the lower bands and 3 m for higher bands. When a 10 m limit is applied in a 3 m chamber, the far-field inverse-distance correction is:

ΔL = 20·log10(10/3) = +10.46 dB

So a 10 m Class B limit of 30 dBµV/m from 30 to 230 MHz becomes 40.46 dBµV/m at 3 m. A 10 m Class A limit of 40 dBµV/m becomes 50.46 dBµV/m at 3 m. The plotted chart uses the rounded 3 m equivalents of 40 and 50 dBµV/m, which is the practical bench convention; keep the 0.46 dB in the uncertainty budget rather than dropping it silently.

The correction is valid only when the measurement is in the far field and the ground reflection geometry is comparable. At 30 MHz the free-space wavelength is 10 m, so a 3 m measurement is not a clean far-field condition for a large EUT. That is why CISPR 32 permits 3 m measurements with the specified correction and why a 3 m pre-scan is a screening tool, not a substitute for the compliance test. If the EUT is large or the cable harness is long, run the 30–230 MHz band at 10 m when the site allows it.

## Conducted emissions: 150 kHz to 30 MHz

Conducted emissions are measured on the AC mains port through a LISN. The Class B quasi-peak limit is 66 to 56 dBµV from 0.15 to 0.5 MHz, decreasing linearly with log frequency, then 56 dBµV from 0.5 to 5 MHz and 60 dBµV from 5 to 30 MHz. The average limit is 10 dB lower: 56 to 46 dBµV from 0.15 to 0.5 MHz, 46 dBµV from 0.5 to 5 MHz, and 50 dBµV from 5 to 30 MHz. Class A is 79 dBµV quasi-peak and 66 dBµV average from 0.15 to 0.5 MHz, 73 dBµV quasi-peak and 60 dBµV average from 0.5 to 30 MHz.

The 13 dB gap at 0.15–0.5 MHz and the 13 to 17 dB gap above 0.5 MHz mean a Class A power supply can look clean on a Class B bench only if the common-mode choke and X-capacitor values are already sized for the stricter average line. Stabilize the LISN impedance before trusting any margin; the procedure in [LISN Impedance Stabilization (150 kHz-30 MHz)](/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/) covers the bonding and cable-dress checks that move readings by several dB.

## Above 1 GHz: average vs peak and the 6 dB step

Above 1 GHz, CISPR 32 uses peak and average detectors. The Class B average limit is 54 dBµV/m at 3 m from 1 to 3 GHz and 54 dBµV/m from 3 to 6 GHz; the peak limit is 74 dBµV/m at 3 m over the same bands. Class A average is 60 dBµV/m and peak is 80 dBµV/m at 3 m. The 6 dB Class A/B step above 1 GHz is smaller than the 10 dB step below 1 GHz because the higher bands are dominated by broadband thermal and switching noise rather than narrowband clock harmonics.

A common bench error is to compare a peak reading against the average limit. A 70 dBµV/m peak at 2.4 GHz is 4 dB below the Class B peak limit of 74 dBµV/m but 16 dB above the average limit of 54 dBµV/m. If the emission is a narrowband clock harmonic, the peak-to-average delta is small and the average detector will confirm the failure. If it is broadband, the average detector may drop the reading by 10 dB or more. Run both detectors on any suspect peak.

## EN 55032 and FCC Part 15B equivalence

EN 55032 Class B and FCC Part 15B Class B share the same 3 m quasi-peak ceilings from 30 MHz to 1 GHz: 40 dBµV/m from 30 to 88 MHz, 43.5 dBµV/m from 88 to 216 MHz, 46 dBµV/m from 216 to 960 MHz, and 54 dBµV/m above 960 MHz. That overlap is why a single 3 m pre-scan can screen both markets in the lower bands. The differences are in the details: FCC Part 15B has no Class A radiated tier, its conducted limits are 48 dBµV quasi-peak and 48 dBµV average from 0.15 to 0.5 MHz and 48 dBµV from 0.5 to 30 MHz, and its above-1 GHz rules use a different average/peak structure. Do not assume an EN 55032 Class A pass is an FCC Part 15B pass.

For clock-harmonic work in the 30–230 MHz band, the FCC and CISPR 32 Class B lines are close enough that the same harmonic-reduction steps apply. The diagnostic sequence in [FCC Part 15B Radiated Emissions 30-230 MHz](/notes/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics/) maps directly onto the CISPR 32 Class B 40 dBµV/m ceiling.

## Bench pre-scan target and uncertainty

The dashed pre-scan target in the chart is 6 dB below Class B. That 6 dB is not arbitrary. A typical 3 m pre-compliance setup carries 3 to 5 dB of combined uncertainty from receiver calibration, antenna factor, cable loss, site imperfections, and EUT positioning. [NIST TN 1886 EMC Measurement Uncertainty](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1886.pdf) lays out the component-by-component budget; the practical rule is to keep the pre-scan reading at least 6 dB below the limit so that a compliance lab reading does not cross the line after its own uncertainty is applied. If the bench reading sits at 38 dBµV/m against a 40 dBµV/m Class B limit, the margin is 2 dB and the risk of a fail at the compliance site is high.

<figure class="eng-svg-box"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" role="img" aria-label="CISPR 32 Class A vs Class B radiated limit step diagram at 3 m with 10 dB and 6 dB gaps and 6 dB pre-scan margin"><rect x="0" y="0" width="820" height="320" fill="#ffffff"/><line x1="80" y1="260" x2="780" y2="260" stroke="#0f172a" stroke-width="2"/><line x1="80" y1="40" x2="80" y2="260" stroke="#0f172a" stroke-width="2"/><text x="430" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#0f172a">Frequency band</text><text x="24" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#0f172a" transform="rotate(-90 24 150)">Limit at 3 m (dBµV/m)</text><line x1="80" y1="220" x2="780" y2="220" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><line x1="80" y1="180" x2="780" y2="180" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><line x1="80" y1="140" x2="780" y2="140" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><line x1="80" y1="100" x2="780" y2="100" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><text x="70" y="224" text-anchor="end" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">40</text><text x="70" y="184" text-anchor="end" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">50</text><text x="70" y="144" text-anchor="end" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">60</text><text x="70" y="104" text-anchor="end" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">70</text><rect x="120" y="100" width="180" height="120" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><rect x="120" y="220" width="180" height="40" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><rect x="360" y="60" width="180" height="160" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><rect x="360" y="180" width="180" height="40" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><rect x="600" y="60" width="180" height="160" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><rect x="600" y="180" width="180" height="40" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="210" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1d4ed8">Class A 50</text><text x="210" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#15803d">Class B 40</text><text x="450" y="50" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1d4ed8">Class A 57</text><text x="450" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#15803d">Class B 47</text><text x="690" y="50" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1d4ed8">Class A 60</text><text x="690" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#15803d">Class B 54</text><line x1="300" y1="100" x2="300" y2="220" stroke="#dc2626" stroke-width="2"/><polygon points="300,100 294,112 306,112" fill="#dc2626"/><polygon points="300,220 294,208 306,208" fill="#dc2626"/><text x="310" y="160" font-family="Arial, sans-serif" font-size="13" fill="#dc2626">10 dB</text><line x1="540" y1="60" x2="540" y2="180" stroke="#dc2626" stroke-width="2"/><polygon points="540,60 534,72 546,72" fill="#dc2626"/><polygon points="540,180 534,168 546,168" fill="#dc2626"/><text x="550" y="120" font-family="Arial, sans-serif" font-size="13" fill="#dc2626">6 dB</text><line x1="120" y1="260" x2="120" y2="220" stroke="#0f172a" stroke-width="1"/><line x1="300" y1="260" x2="300" y2="220" stroke="#0f172a" stroke-width="1"/><line x1="360" y1="260" x2="360" y2="180" stroke="#0f172a" stroke-width="1"/><line x1="540" y1="260" x2="540" y2="180" stroke="#0f172a" stroke-width="1"/><line x1="600" y1="260" x2="600" y2="180" stroke="#0f172a" stroke-width="1"/><line x1="780" y1="260" x2="780" y2="180" stroke="#0f172a" stroke-width="1"/><text x="210" y="278" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">30–230 MHz</text><text x="450" y="278" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">230–1000 MHz</text><text x="690" y="278" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0f172a">1–6 GHz</text><text x="430" y="24" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#0f172a">CISPR 32 radiated limit step at 3 m</text></svg><figcaption>Class A vs Class B radiated limit steps at 3 m: 10 dB gap from 30 MHz to 1 GHz, 6 dB gap above 1 GHz, and the 6 dB pre-scan margin below Class B.</figcaption></figure>

## Failure triage: where the 10 dB goes

When a Class B pre-scan fails while Class A passes, the failure is usually in one of three places. First, the 30–230 MHz band: cable harness common-mode current on the mains or display cable radiates efficiently at 30 to 100 MHz. A ferrite clamp on the harness should move the reading by 6 to 10 dB; if it does not, the source is on the board or in the enclosure seam. Second, the 230 MHz to 1 GHz band: clock harmonics and switching-regulator edges. Check the highest-frequency clock and its third and fifth harmonics against the 47 dBµV/m Class B line. Third, above 1 GHz: narrowband harmonics from high-speed serial links and DDR clocks. Use a near-field probe to locate the source before changing the enclosure; the orientation procedure in [Near-Field Loop Probe Orientation Guide](/notes/near-field-probe-loop-orientation-guide/) keeps the probe reading repeatable.

If the failure is a seam or aperture leak, the fix is mechanical, not a filter. The attenuation of a slot is set by its longest dimension relative to wavelength; the [Skin Depth & Cutoff Calculator](/calculator/) gives the cutoff frequency for a given slot length and the skin depth at the offending frequency. A 100 mm seam has a cutoff near 1.5 GHz, so it will leak above 1 GHz even if the board is clean.

## Pre-compliance checklist

1. Confirm Class A or Class B before the first sweep; set the analyzer limit line to the 3 m equivalent and add the 6 dB pre-scan offset.
2. Apply the +10.46 dB correction explicitly when converting 10 m limits to 3 m, and keep the 0.46 dB in the uncertainty budget.
3. Run quasi-peak and average detectors on every peak within 10 dB of the limit; do not compare peak readings to average limits.
4. Stabilize the LISN and cable dress before recording conducted data; a 3 dB change from cable position invalidates the margin.
5. Treat any reading within 6 dB of the Class B line as a fail for pre-compliance purposes and fix the source before booking the compliance test.
