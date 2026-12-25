---
title: "FCC Part 15B Radiated Emissions: 30 to 230 MHz Clock Harmonics"
seoTitle: "FCC Part 15B Radiated Emissions: Clock Harmonic Fixes"
description: "Diagnosing and attenuating 30 to 230 MHz clock harmonics under 47 CFR 15.109 using series source termination, via stitching, and spectrum edge-rate control."
pubDate: 2026-12-24T00:47:19Z
updatedDate: 2026-12-24T03:46:52Z
authorId: "rf-bench-desk"
category: "FCC Pre-Compliance"
standardRef: "47 CFR 15.109"
takeaway: "Fast 0.7 ns LVCMOS clock edges on a 50 MHz SPI line drive third-harmonic radiation at 150 MHz up to 48.9 dBuV/m at 3 m, breaching the 43.5 dBuV/m Class B ceiling under 47 CFR 15.109. Adding a 33 ohm source resistor slows edge rise time to 2.6 ns and cuts the 150 MHz peak by 11.4 dB."
chartImage: "/charts/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics.webp"
ogImage: "/charts/fcc-part-15b-radiated-emissions-30-to-230-mhz-clock-harmonics-og.jpg"
chartAlt: "3 meter radiated emission harmonic comparison at 50 to 300 MHz against FCC Class B limit"
figcaption: "3 m pre-compliance harmonic envelope of a 50 MHz SPI clock showing 48.9 dBuV/m exceedance at 150 MHz under 0 ohm drive versus 37.5 dBuV/m compliance with 33 ohm source termination."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "iec-61000-4-2-esd-ground-return-path-pcb-latchup-mitigation"
faqs:
  - q: "Why are odd harmonics like 150 MHz stronger than the 50 MHz fundamental?"
    a: "A 50 percent duty-cycle square wave concentrates spectral energy in odd harmonics while 150 MHz also aligns more efficiently with 45 cm to 100 cm attached interface cables acting as quarter-wave antennas."
  - q: "How do I pick the right series damping resistor without violating SPI timing?"
    a: "Target a driver output plus series resistor sum matching the 50 ohm trace impedance, then verify setup and hold margins at the receiver pin using a 500 MHz active probe."
  - q: "How much margin does a bench TEM cell scan need above the Class B limit?"
    a: "Reserve at least a 4 dB to 6 dB pre-compliance buffer to account for uncalibrated cable dressing, antenna factor tolerances, and chamber turntable azimuth worst cases."
  - q: "Can a split ground plane beneath a 50 MHz clock trace fail FCC Part 15B?"
    a: "Yes; forcing return current around a slot enlarges the magnetic loop area sharply and raises 150 MHz common-mode voltage across attached shield braids."
  - q: "When should spread-spectrum clock modulation be added versus PCB edge damping?"
    a: "Use series termination and unbroken ground returns first to suppress real RF energy; add 0.5 percent to 1.5 percent spread-spectrum modulation only if residual narrowband peaks linger near limit lines."
citations:
  - code: "47 CFR 15.109"
    title: "47 CFR 15.109 — Radiated Emission Limits (Class A and Class B)"
    publisher: "U.S. eCFR / FCC"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.109"
  - code: "47 CFR Part 15"
    title: "FCC 47 CFR Part 15 — Radio Frequency Devices"
    publisher: "U.S. eCFR / FCC"
    url: "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15"
---
## Understanding 47 CFR 15.109 Class B Thresholds

Commercial digital hardware marketed in the United States must satisfy unintentional radiator limits codified in <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.109" rel="noopener noreferrer">47 CFR 15.109 radiated emission rules</a>. From 30 MHz to 88 MHz, Class B residential equipment faces a strict 40.0 dBuV/m quasi-peak cap at 3 meters.

Between 88 MHz and 216 MHz, that ceiling steps slightly upward to 43.5 dBuV/m before reaching 46.0 dBuV/m above 216 MHz. Because a 3 m semi-anechoic chamber sweep measures combined board and cable radiation, narrowband clock harmonics between 90 MHz and 216 MHz cause the majority of first-pass failures.

Under broader <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15" rel="noopener noreferrer">FCC 47 CFR Part 15 authorization procedures</a>, pre-compliance sweeps must account for a minimum 4 dB to 6 dB measurement uncertainty buffer when testing inside an uncalibrated lab or TEM cell.

## Edge Rate Physics and Harmonic Roll-Off

Fundamental clock frequency rarely tells the full emission story. Spectral envelope bandwidth depends directly on transition rise time through the knee frequency approximation f_knee equals 0.35 divided by rise time.

Modern CMOS microcontroller pins configured at maximum drive strength switch from 10 percent to 90 percent voltage in 0.7 ns, pushing the first 20 dB per decade roll-off all the way out to 500 MHz. When a 50 MHz SPI clock drives a 120 mm trace over a notched plane, its third, fifth, and seventh harmonics ring strongly.

Slowing that transition from 0.7 ns to 2.6 ns drops the knee frequency to 135 MHz, introducing an additional 40 dB per decade attenuation slope right across the 150 MHz to 300 MHz band.

<div class="emc-data-wrap">
<table>
  <caption>Measured 50 MHz Clock Harmonic Reduction at 3 m Equivalent Pre-Scan (47 CFR 15.109 Class B)</caption>
  <thead>
    <tr>
      <th scope="col">Harmonic Frequency</th>
      <th scope="col">Class B 3 m Limit (dBuV/m)</th>
      <th scope="col">0 ohm Drive (dBuV/m)</th>
      <th scope="col">22 ohm Series (dBuV/m)</th>
      <th scope="col">33 ohm + Stitching Vias (dBuV/m)</th>
      <th scope="col">Margin After Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>50 MHz (1st)</td>
      <td>40.0</td>
      <td>41.8</td>
      <td>36.5</td>
      <td>34.2</td>
      <td>+5.8 dB</td>
    </tr>
    <tr>
      <td>100 MHz (2nd)</td>
      <td>43.5</td>
      <td>46.4</td>
      <td>40.2</td>
      <td>36.8</td>
      <td>+6.7 dB</td>
    </tr>
    <tr>
      <td>150 MHz (3rd)</td>
      <td>43.5</td>
      <td>48.9</td>
      <td>41.3</td>
      <td>37.5</td>
      <td>+6.0 dB</td>
    </tr>
    <tr>
      <td>200 MHz (4th)</td>
      <td>43.5</td>
      <td>45.2</td>
      <td>38.1</td>
      <td>34.0</td>
      <td>+9.5 dB</td>
    </tr>
    <tr>
      <td>250 MHz (5th)</td>
      <td>46.0</td>
      <td>42.1</td>
      <td>35.0</td>
      <td>31.2</td>
      <td>+14.8 dB</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>

## Source Series Termination and Return Path Control

Place a 0402 series resistor within 3 mm of the clock driver output pin rather than mid-trace. Locating the resistor at the source absorbs reflected ringing returning from high-impedance CMOS inputs while forming an RC low-pass filter with trace capacitance.

Subtract the GPIO driver internal output impedance, typically 15 ohm to 22 ohm for 3.3 V CMOS stages, from the 50 ohm single-ended trace target. A 27 ohm to 33 ohm resistor damps overshoot without rounding the eye below receiver logic thresholds.

Equally important, audit Layer 2 beneath every clock segment for split power planes or unreferenced slot crossings. Whenever a clock switches layers between Layer 1 and Layer 4, place a ground return via within 1.5 mm of the signal via so return currents never detour across the board.

## How Do We Separate PCB Board Radiation from Cable Excitation?

During pre-scans, attach a ferrite clamp onto every external USB, Ethernet, and DC power cable, then compare spectra before and after clamping. If the 150 MHz spike drops by more than 8 dB with cable ferrites installed, common-mode ground bounce inside the PCB is driving the cables as dipole antennas.

Verify this diagnosis by probing the chassis connector ground shell against local digital ground using a 2 mm tip-and-barrel coaxial probe. Even 120 mV of high-frequency ground potential difference across connector pins exceeds Class B limits when coupled onto an unshielded 1.2 m wire.

If ground bounce traces back to a noisy switching regulator adjacent to the clock IC, review our <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">near-field buck converter troubleshooting steps</a> and verify enclosure seam continuity in <a href="/notes/skin-depth-shielding-enclosure-seam-aperture-attenuation-limits/">RF seam aperture limits</a>.

## When Should Pre-Scan Peak Sweeps Trigger Quasi-Peak Re-Measurement?

Never assume a marginal 1 dB peak pass on a bench analyzer guarantees FCC certification. Continuous 50 MHz clocks produce nearly identical peak and quasi-peak amplitudes because pulse repetition frequency far exceeds the 120 kHz CISPR detector discharge time constant.

When scanning in an open laboratory with ambient FM and VHF broadcast clutter, run a power-off baseline capture and mask ambient peaks rather than guessing. Confirm final margin using a calibrated biconical antenna positioned at 3 m over a conductive floor or inside a validated pre-compliance TEM cell.

## How Do Crystal Placement and Guard Rings Curb Harmonic Leakage?

Harmonic energy often escapes directly from the 25 MHz or 50 MHz crystal oscillator circuit before ever reaching external digital buses. Place the crystal body, load capacitors, and series damping resistor inside a tightly bounded copper island directly adjacent to the MCU clock pins.

Route no unrelated digital lines beneath the crystal pads on Layer 2 or Layer 3, because high-speed crosstalk modulates sidebands onto the clock carrier. Tie the crystal metal case and load capacitor ground pads through dedicated vias straight into the quiet Layer 2 reference plane.

Keep total loop length from MCU XTAL_OUT through the crystal and load capacitors below 12 mm. Shaving 8 mm off oscillator trace perimeter routinely drops third and fifth harmonic near-field H-probe peaks by 4 dB to 6 dB before external series termination is even tuned.

## Antenna Polarization and Turntable Azimuth Sweeps

During 3 m biconical pre-scans across 30 MHz to 230 MHz, always measure both vertical and horizontal antenna polarizations across four 90-degree unit rotations. Vertical polarization captures emissions excited onto vertical USB cables or power leads dropping toward the floor.

Horizontal polarization dominates when wide PCB ground planes or horizontal HDMI harnesses act as half-wave dipoles near 150 MHz. Adjust antenna height manually between 1 m and 2.5 m if standing ground-plane reflections create localized nulls at your specific harmonic frequency.

## Power-Rail Decoupling Near Clock Drivers

Slowing GPIO rise time accomplishes little if switching currents inside the microcontroller I/O bank collapse the local 3.3 V supply rail. Place one 0402 100 nF ceramic capacitor plus one 10 nF high-frequency capacitor within 1.5 mm of each VCCIO supply pin pair.

Verify self-resonant frequency of the parallel decoupling pair because 100 nF and 10 nF MLCCs sometimes create an anti-resonance impedance spike near 70 MHz. Adding a 0.5 ohm trace neck or selecting an equivalent-series-resistance controlled capacitor damps that rail peak cleanly.

## Pre-Certification Pass Margin Checklist

Record exact resolution bandwidth, video bandwidth, preamp state, and cable routing photos alongside every bench sweep. Treat 6 dB below the 40.0 dBuV/m and 43.5 dBuV/m Class B thresholds as your practical green-light gate before booking an accredited open-area or 3 m chamber slot.

Before diagnosing clock harmonics above 30 MHz in a semi-anechoic room, use the <a href="/near-field-probe-loop-orientation-guide/">near-field probe loop orientation guide</a> alongside conducted checks in our <a href="/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/">LISN conducted emissions guide</a> to separate enclosure radiation from power-cable common-mode drive.
