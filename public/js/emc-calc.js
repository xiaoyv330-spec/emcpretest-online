(function () {
  const MATERIALS = {
    copper: { label: 'Copper C1100 (100% IACS)', sigma: 5.8e7, ur0: 1.0, fc: 1e12 },
    aluminum: { label: 'Aluminum 6061/5052 (43% IACS)', sigma: 2.5e7, ur0: 1.0, fc: 1e12 },
    brass: { label: 'Brass C2680 (28% IACS)', sigma: 1.62e7, ur0: 1.0, fc: 1e12 },
    c7521: { label: 'Nickel Silver C7521 (6.2% IACS)', sigma: 3.6e6, ur0: 1.0, fc: 1e12 },
    sus304: { label: 'Stainless Steel 304 (2.4% IACS)', sigma: 1.39e6, ur0: 1.02, fc: 1e12 },
    spcc: { label: 'Carbon Steel SPCC (12% IACS)', sigma: 6.96e6, ur0: 250.0, fc: 1.5e6 }
  };

  function clampNum(raw, fallback, min, max) {
    const n = Number(raw);
    if (!Number.isFinite(n)) return fallback;
    return Math.min(max, Math.max(min, n));
  }

  function runCalc() {
    const freqInput = document.getElementById('emc-freq-mhz');
    const matSelect = document.getElementById('emc-material');
    const thickInput = document.getElementById('emc-thick-mm');
    const slotInput = document.getElementById('emc-slot-mm');
    const distInput = document.getElementById('emc-dist-mm');
    if (!freqInput || !matSelect || !slotInput) return;

    const fMHz = clampNum(freqInput.value, 100, 0.01, 40000);
    const fHz = fMHz * 1e6;
    const mat = MATERIALS[matSelect.value] || MATERIALS.copper;
    const tMm = thickInput ? clampNum(thickInput.value, 0.25, 0.01, 20) : 0.25;
    const tMeters = tMm * 1e-3;
    const slotMm = clampNum(slotInput.value, 12, 0.2, 1000);
    const distMm = distInput ? clampNum(distInput.value, 15, 1, 10000) : 15;

    const mu0 = 4 * Math.PI * 1e-7;
    const c = 2.99792458e8;

    // Effective permeability roll-off for ferromagnetic steels
    const urEff = mat.ur0 > 2
      ? 1 + (mat.ur0 - 1) / (1 + Math.pow(fHz / mat.fc, 1.2))
      : mat.ur0;
    const mu = mu0 * urEff;

    const deltaM = Math.sqrt(1 / (Math.PI * fHz * mu * mat.sigma));
    const deltaUm = deltaM * 1e6;
    const ratio = tMeters / deltaM;
    const rawAbsDb = 8.686 * ratio;

    const lambdaM = c / fHz;
    const nfBoundaryMm = (lambdaM / (2 * Math.PI)) * 1000;
    const distM = distMm * 1e-3;
    const isNearField = distMm < nfBoundaryMm;

    const sigmaRel = mat.sigma / 5.8e7;
    const rPlaneDb = 168.15 + 10 * Math.log10(sigmaRel / (urEff * fHz));
    const rMagDb = 14.6 + 10 * Math.log10((fHz * Math.pow(distM, 2) * sigmaRel) / urEff);
    const reflectionDb = Math.max(0, Math.min(120, isNearField ? rMagDb : rPlaneDb));

    const slotM = slotMm * 1e-3;
    const rawSlotDb = Math.max(0, 20 * Math.log10(lambdaM / (2 * slotM)));
    const seSlotDb = Math.min(120, rawSlotDb);

    const absDisplay = rawAbsDb > 120
      ? '>120 dB (120 dB Cap)*'
      : rawAbsDb.toFixed(1) + ' dB';

    const probeTip = fMHz < 50
      ? '10-20 mm H-loop (sensitivity priority)'
      : fMHz < 500
      ? '5 mm H-loop (trace isolation)'
      : '1-2 mm micro H-loop or E-stub';

    const setVal = (id, txt) => {
      const el = document.getElementById(id);
      if (el) el.textContent = txt;
    };

    setVal('emc-out-skin', deltaUm >= 1000 ? (deltaUm / 1000).toFixed(2) + ' mm' : deltaUm.toFixed(2) + ' um');
    setVal('emc-out-abs', absDisplay);
    setVal('emc-out-ref', reflectionDb.toFixed(1) + ' dB');
    setVal('emc-out-slot', rawSlotDb > 120 ? '>120 dB (Cap)' : seSlotDb.toFixed(1) + ' dB');
    setVal('emc-out-boundary', nfBoundaryMm >= 1000 ? (nfBoundaryMm / 1000).toFixed(2) + ' m' : nfBoundaryMm.toFixed(1) + ' mm');
    setVal('emc-out-regime', isNearField ? 'Near-Field (r < lambda/2pi)' : 'Far-Field Plane Wave');
    setVal('emc-out-probe', probeTip);
  }

  document.addEventListener('DOMContentLoaded', function () {
    const root = document.getElementById('emc-calculator-root');
    if (!root) return;
    root.querySelectorAll('input, select').forEach(function (el) {
      el.addEventListener('input', runCalc);
      el.addEventListener('change', runCalc);
    });
    runCalc();
  });
})();
