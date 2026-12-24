export interface AuthorProfile {
  id: string;
  name: string;
  role: string;
  credentials: string;
  bio: string;
}

export const AUTHORS: Record<string, AuthorProfile> = {
  'marcus-holloway': {
    id: 'marcus-holloway',
    name: 'Marcus Holloway',
    role: 'Principal EMC Test Engineer',
    credentials: 'B.S.E.E., 14 years in automotive & ITE pre-compliance benches',
    bio: 'Leads bench-level radiated and conducted emission diagnostics covering CISPR 25, FCC Part 15B, and DC-DC power stage debugging.',
  },
  'elena-novak': {
    id: 'elena-novak',
    name: 'Elena Novak',
    role: 'RF Pre-Compliance Specialist',
    credentials: 'M.S. RF Systems, near-field probe & LISN fixture instrumentation',
    bio: 'Focuses on near-field H/E spatial mapping, enclosure seam attenuation, and repeatable LISN conducted pre-scans.',
  },
  'david-takahashi': {
    id: 'david-takahashi',
    name: 'David Takahashi',
    role: 'Automotive Harness Consultant',
    credentials: '11 years in vehicle wire-harness EMC & ESD return-path design',
    bio: 'Specializes in CAN FD common-mode choke impedance selection, cable shield transfer impedance, and IEC 61000-4-2 latch-up mitigation.',
  },
};

export const SITE_META = {
  brand: 'EMC Pretest Lab Notes',
  shortBrand: 'EMC Pretest',
  domain: 'emcpretest.online',
  origin: 'https://emcpretest.online',
  email: 'desk@emcpretest.online',
  tagline: 'Independent bench notes on RF pre-compliance, CISPR 25 harness emissions, FCC Part 15B limits, and near-field troubleshooting.',
};
