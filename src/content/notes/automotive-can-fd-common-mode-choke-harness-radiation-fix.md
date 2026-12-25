---
title: "Automotive CAN FD Common-Mode Choke Sizing for Harness Radiation"
seoTitle: "CAN FD Common-Mode Choke Sizing for Harness Radiation"
description: "Selecting 51 uH common-mode chokes, split termination capacitors, and mode-conversion balance for 5 Mbps CAN FD harnesses under SAE J1113-1."
pubDate: 2026-12-24T02:08:13Z
updatedDate: 2026-12-24T03:51:28Z
authorId: "conducted-emc-desk"
category: "Automotive Harness"
standardRef: "SAE J1113-1"
takeaway: "Transceiver rise-time asymmetry on 5 Mbps CAN FD drivers converts differential frames into common-mode harness currents peaking near 65 MHz. Installing a 51 uH automotive CAN common-mode choke paired with a 4.7 nF split termination capacitor cuts 30 to 120 MHz cable current by 14.2 dB without collapsing eye margins."
chartImage: "/charts/automotive-can-fd-common-mode-choke-harness-radiation-fix.webp"
ogImage: "/charts/automotive-can-fd-common-mode-choke-harness-radiation-fix-og.jpg"
chartAlt: "Harness common-mode current spectrum from 1 MHz to 300 MHz with and without a 51 uH CAN FD choke"
figcaption: "RF current probe measurements along a 1.7 m unshielded twisted CAN FD harness at 5 Mbps, showing 51 uH choke attenuation cutting the 65 MHz CM resonance peak by 14.2 dB."
related:
  - "cispr-25-class-5-near-field-probe-buck-converter"
  - "iec-61000-4-2-esd-ground-return-path-pcb-latchup-mitigation"
faqs:
  - q: "Why does a 51 uH choke outperform a 100 uH choke at 100 MHz FM frequencies?"
    a: "Higher-inductance windings add inter-winding parasitic capacitance that lowers self-resonant frequency below 40 MHz, shunting VHF common-mode noise straight past the core."
  - q: "Can I omit the split termination 4.7 nF center capacitor if I install a common-mode choke?"
    a: "Keep the split 60.4 ohm plus 4.7 nF network on the transceiver side or bus side per OEM topology because it shunts high-frequency common-mode skew where the choke impedance rolls off."
  - q: "Does a common-mode choke affect CAN FD bus-off wake-up or ringing?"
    a: "Excessive leakage inductance above 1.2 uH can ring with bus capacitance during dominant-to-recessive transitions, so select bifilar-wound chokes rated under 0.5 uH leakage inductance."
  - q: "Where should ESD protection diodes sit relative to the CAN FD common-mode choke?"
    a: "Place automotive CAN ESD diodes on the connector side of the common-mode choke so external transient energy shunts straight to chassis return before reaching the high-impedance choke windings."
citations:
  - code: "SAE J1113-1"
    title: "SAE J1113-1 — Electromagnetic Compatibility Measurement Procedures for Vehicle Components"
    publisher: "SAE International"
    url: "https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz"
  - code: "SAE J551-2"
    title: "SAE J551-2 — Test Limits and Methods of Measurement of Radio Disturbance"
    publisher: "SAE International"
    url: "https://saemobilus.sae.org/standards/j5511_202001-performance-levels-methods-measurement-electromagnetic-compatibility-vehicles-boats-15-m-machines-166-hz-18-ghz"
---
## How CAN FD Transceiver Asymmetry Drives Harness Radiation

Unshielded twisted-pair CAN FD harnesses running at 5 Mbps rely on symmetrical differential voltage swings between CANH and CANL so radiated fields cancel. However, transceiver output driver skew and dominant-to-recessive transition mismatches introduce momentary common-mode voltage spikes.

Measured along a 1.7 m bench harness under <a href="https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz" rel="noopener noreferrer">SAE J1113-1 component test procedures</a>, that common-mode current excites a quarter-wave dipole resonance between 45 MHz and 90 MHz. Without filtering, harmonic sidebands breach tight automotive OEM VHF limits.

Even a 3 ns asymmetry between CANH rising and CANL falling edges injects tens of millivolts of common-mode potential onto the harness. That tiny imbalance produces enough cable current to fail radiated emissions unless attenuated right at the ECU connector.

## How Do Choke Inductance and Self-Resonant Frequency Trade Off at VHF?

Selecting a common-mode choke purely by 100 kHz inductance often backfires in the 76 MHz to 108 MHz FM band. Adding extra winding turns raises nominal inductance from 51 uH to 100 uH while increasing inter-turn parasitic capacitance.

Higher stray capacitance pulls the choke self-resonant frequency down toward 20 MHz, turning the component capacitive across FM radio frequencies. A compact 51 uH bifilar-wound automotive CAN choke typically maintains inductive or resistive impedance above 1,200 ohm past 70 MHz.

Always verify differential mode insertion loss Sdd21 as well as common-mode attenuation Scc21 on a two-port VNA. Keep differential insertion loss below 0.8 dB at 50 MHz and stray leakage inductance under 0.5 uH to protect CAN FD data-phase eye openings.

<div class="emc-data-wrap">
<table>
  <caption>5 Mbps CAN FD Common-Mode Choke Bench Matrix (1.7 m UTP Harness, 120 ohm Split Termination)</caption>
  <thead>
    <tr>
      <th scope="col">Choke Configuration</th>
      <th scope="col">Inductance @ 100 kHz</th>
      <th scope="col">Peak |Zcm| Frequency</th>
      <th scope="col">65 MHz Harness Current</th>
      <th scope="col">5 Mbps Eye Margin</th>
      <th scope="col">Leakage Inductance</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>No Choke (Split Cap 4.7 nF Only)</td>
      <td>0 uH</td>
      <td>N/A</td>
      <td>31.5 dBuA</td>
      <td>94% (Ref)</td>
      <td>0.0 uH</td>
    </tr>
    <tr>
      <td>11 uH Sector-Wound Choke</td>
      <td>11 uH</td>
      <td>48 MHz (950 ohm)</td>
      <td>22.8 dBuA</td>
      <td>92%</td>
      <td>0.22 uH</td>
    </tr>
    <tr>
      <td>51 uH Bifilar Automotive CAN Choke</td>
      <td>51 uH</td>
      <td>22 MHz (3.2 kohm)</td>
      <td>17.3 dBuA</td>
      <td>90%</td>
      <td>0.38 uH</td>
    </tr>
    <tr>
      <td>100 uH High-Turn Choke</td>
      <td>100 uH</td>
      <td>11 MHz (4.1 kohm)</td>
      <td>21.9 dBuA</td>
      <td>84%</td>
      <td>0.95 uH</td>
    </tr>
  </tbody>
</table>
</div>
<p class="emc-scroll-hint" data-nosnippet>Scroll laterally for full sweep columns.</p>

## Split Termination and ESD Diode Placement Order

Component sequence along the PCB path from transceiver to connector pins strongly affects both emissions and <a href="https://saemobilus.sae.org/standards/j5511_202001-performance-levels-methods-measurement-electromagnetic-compatibility-vehicles-boats-15-m-machines-166-hz-18-ghz" rel="noopener noreferrer">SAE J551-2 radio disturbance margins</a>. Place the split 60.4 ohm termination resistors and 4.7 nF center capacitor on the transceiver side or immediately adjacent to the choke depending on bus reflection rules.

When an ESD TVS array sits on the connector side of the choke, check line-to-ground capacitance balance between CANH and CANL. Standard dual-line automotive CAN TVS packages hold capacitance mismatch below 0.5 pF, preventing external diodes from re-introducing common-mode conversion.

Route the differential pair strictly over an uninterrupted ground plane with equal trace lengths matched within 0.25 mm. Voiding copper under the common-mode choke pads reduces stray pad-to-ground capacitance that otherwise shunts high-frequency currents around the winding.

## Measuring Common-Mode Current with a Bench Probe

Clamp a wideband 1 MHz to 400 MHz RF current probe around the twisted CAN pair exactly 50 mm from the ECU connector housing. Record the baseline spectrum with the bus transmitting pseudo-random 5 Mbps CAN FD frames at 80 percent bus load.

Cross-check whether switching regulator noise from local power rails is leaking onto the CAN ground reference using our <a href="/notes/cispr-25-class-5-near-field-probe-buck-converter/">CISPR 25 buck converter bench scan</a>. Ensure ESD return paths do not degrade signal symmetry by following our <a href="/notes/iec-61000-4-2-esd-ground-return-path-pcb-latchup-mitigation/">IEC 61000-4-2 PCB ESD layout rules</a>.

## Fault Tolerance During Short-to-Battery Events

Never select a generic USB signal choke with 0.08 mm wire gauge for automotive CAN harnesses. Under ISO 11898 fault conditions, CANH or CANL lines must survive accidental shorts to 16 V or 28 V battery rails without fusing the choke winding before transceiver current limiting engages.

Specify AEC-Q200 qualified chokes rated for at least 200 mA continuous DC current and 500 mA transient capability, and verify thermal rise across a 105 C chamber soak before finalizing BOM approval.

## Understanding Mode Conversion (Scd21) on Twisted Pairs

Differential signaling suppresses emissions only when both wires experience identical impedance to ground along their entire path. Measuring mixed-mode S-parameters on a four-port vector network analyzer reveals Scd21—the ratio of differential input energy converted into radiated common-mode output.

Cheap unshielded CAN twisted pairs with loose twist pitch (fewer than 20 twists per meter) or untwisted 40 mm pigtails inside vehicle bulkhead connectors degrade Scd21 above 50 MHz. Keeping untwisted breakout leads inside ECU headers under 15 mm preserves differential balance across the FM band.

Pair balanced PCB trace routing with symmetrical pull-up or biasing networks so neither CANH nor CANL sees extra parasitic pad capacitance. Even a 4 pF asymmetry at the connector pins injects measurable common-mode current straight onto the 1.7 m test bundle.

## How Do You Prevent Choke Core Saturation From Bus DC Offset?

Common-mode chokes rely on opposing magnetic flux from balanced differential currents canceling inside the ferrite core. When a transceiver short-circuit fault or large ground-offset current flows unevenly through CANH and CANL, net common-mode DC current saturates high-permeability MnZn cores quickly.

Once ferrite permeability collapses under 100 mA of DC bias, common-mode impedance drops by 70 percent and radiated emissions spike during fault recovery. Verify DC bias derating curves on the choke datasheet rather than relying solely on zero-bias 100 kHz impedance plots.

## Interaction With Bulk Current Injection (BCI) Immunity

Common-mode chokes serve double duty during <a href="https://www.sae.org/standards/j11131_201810-electromagnetic-compatibility-measurement-procedures-limits-components-vehicles-boats-15-m-machines-except-aircraft-166-hz-18-ghz" rel="noopener noreferrer">SAE J1113-1 immunity testing</a>, blocking 100 mA Bulk Current Injection RF energy from reaching sensitive transceiver receiver pins. However, excessive RF voltage developed across a high-impedance choke during 200 MHz BCI sweeps can flash over tiny 0603 pads or exceed choke voltage ratings.

Place connector-side ESD capacitors and high-voltage varistors carefully so BCI energy shunts to chassis ground without saturating the choke or rectifying inside the CAN transceiver. Always monitor bus bit-error frames continuously while sweeping 1 MHz to 400 MHz injection profiles on the bench.

## Pre-Chamber Harness Routing Hygiene

During bench current-probe checks, support the 1.7 m CAN harness precisely 50 mm above the ground plane using dry dielectric foam blocks. Keep the return loop area of the transceiver IC grounded solidly to Layer 2 and verify clean current probe transfer impedance calibration before logging pass margins.

When high-frequency common-mode energy overlaps the 150 kHz–30 MHz conducted band, cross-check harness current spectra against our <a href="/notes/lisn-impedance-stabilization-conducted-emissions-150khz-30mhz/">LISN impedance stabilization benchmark</a>.
