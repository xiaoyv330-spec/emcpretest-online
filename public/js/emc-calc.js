(function () {
  const MATERIALS = {
    copper: { label: 'Copper C1100 (100% IACS)', sigma: 5.8e7, ur: 1.0 },
    aluminum: { label: 'Aluminum 6061/5052 (43% IACS)', sigma: 2.5e7, ur: 1.0 },
    brass: { label: 'Brass C2680 (28% IACS)', sigma: 1.62e7, ur: 1.0 },
    c7521: { label: 'Nickel Silver C7521 (6.2% IACS)', sigma: 3.6e6, ur: 1.0 },
    sus304: { label: 'Stainless Steel 304 (2.4% IACS)', sigma: 1.39e6, ur: 1.02 },
    spcc: { label: 'Carbon Steel SPCC (12% IACS)', sigma: 6.96e6, ur: 250.0 },
  };

  function runCalc() {
    const freqInput = document.getElementById('emc-freq-mhz');
    const matSelect = document.getElementById('emc-material');
    const thickInput = document.getElementById('emc-thick-mm');
    const slotInput = document.getElementById('emc-slot-mm');
    const distInput = document.getElementById('emc-dist-mm');
    if (!freqInput || !matSelect || !thickInput || !slotInput || !distInput) return;

    const fMHz = Math.max(0.01, parseFloat(freqInput.value) || 100);
    const fHz = fMHz * 1e6;
    const mat = MATERIALS[matSelect.value] || MATERIALS.copper;
    const tMm = Math.max(0.01, parseFloat(thickInput.value) || 0.25);
    const tMeters = tMm * 1e-3;
    const slotMm = Math.max(0.2, parseFloat(slotInput.value) || 12);
    const distMm = Math.max(1, parseFloat(distInput.value) || 15);

    const mu0 = 4 * Math.PI * 1e-7;
    const c = 2.99792458e8;
    const mu = mu0 * mat.ur;

    // Skin depth in meters and micrometers
    const deltaM = Math.sqrt(1 / (Math.PI * fHz * mu * mat.sigma));
    const deltaUm = deltaM * 1e6;
    const ratio = tMeters / deltaM;
    const absDb = 8.686 * ratio;

    // Near-field vs far-field wave impedance crossover: lambda / (2*pi)
    const lambdaM = c / fHz;
    const nfBoundaryMm = (lambdaM / (2 * Math.PI)) * 1000;
    const distM = distMm * 1e-3;
    const isNearField = distMm < nfBoundaryMm;

    // Schelkunoff plane-wave vs near-field H-field reflection estimate
    const sigmaRel = mat.sigma / 5.8e7;
    const rPlaneDb = 168.15 + 10 * Math.log10(sigmaRel / (mat.ur * fHz));
    const rMagDb = 14.6 + 10 * Math.log10((fHz * Math.pow(distM, 2) * sigmaRel) / mat.ur);
    const reflectionDb = isNearField ? Math.max(0, rMagDb) : Math.max(0, rPlaneDb);

    // Slot aperture attenuation limit
    const slotM = slotMm * 1e-3;
    const seSlotDb = Math.max(0, 20 * Math.log10(lambdaM / (2 * slotM)));

    // Recommended probe loop size
    const probeTip = fMHz < 50 ? '10-20 mm H-loop (sensitivity priority)' : fMHz < 500 ? '5 mm H-loop (trace isolation)' : '1-2 mm micro H-loop or E-stub';

    const setVal = (id, txt) => {
      const el = document.getElementById(id);
      if (el) el.textContent = txt;
    };

    setVal('emc-out-skin', deltaUm >= 1000 ? (deltaUm / 1000).toFixed(2) + ' mm' : deltaUm.toFixed(2) + ' um');
    setVal('emc-out-abs', absDb.toFixed(1) + ' dB');
    setVal('emc-out-ref', reflectionDb.toFixed(1) + ' dB');
    setVal('emc-out-slot', seSlotDb.toFixed(1) + ' dB');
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
