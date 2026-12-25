export interface ContributorDesk {
  id: string;
  name: string;
  role: string;
  scope: string;
}

export const CONTRIBUTORS: Record<string, ContributorDesk> = {
  'rf-bench-desk': {
    id: 'rf-bench-desk',
    name: 'EMC Pretest Editorial Desk',
    role: 'RF & Automotive Bench Contributor',
    scope: 'Covers CISPR 25 near-field diagnostics, buck converter switch-node damping, and pre-scan probe repeatability.',
  },
  'conducted-emc-desk': {
    id: 'conducted-emc-desk',
    name: 'Conducted & ESD Systems Desk',
    role: 'Pre-Compliance Contributor',
    scope: 'Focuses on 47 CFR 15.107 LISN DM/CM separation, IEC 61000-4-2 ESD return routing, and CAN FD common-mode chokes.',
  },
  'shielding-physics-desk': {
    id: 'shielding-physics-desk',
    name: 'Enclosure & Shielding Desk',
    role: 'EMC Packaging Contributor',
    scope: 'Documents conductor skin-depth thresholds, slot aperture cutoffs, and board-level via fencing.',
  },
};

export const SITE_META = {
  brand: 'EMC Pretest Lab Notes',
  shortBrand: 'EMC Pretest',
  domain: 'emcpretest.online',
  origin: 'https://emcpretest.online',
  orgId: 'https://emcpretest.online/#organization',
  email: 'desk@emcpretest.online',
  logoUrl: 'https://emcpretest.online/icon-512.png',
  tagline: 'Independent bench notes on RF pre-compliance, CISPR 25 harness emissions, FCC Part 15B limits, and near-field troubleshooting.',
  corePagesLastmod: {
    '/': '2026-12-25T09:48:00Z',
    '/calculator/': '2026-12-24T04:03:42Z',
    '/about/': '2026-12-24T04:05:11Z',
    '/privacy-policy/': '2026-12-24T04:06:29Z',
    '/terms/': '2026-12-24T04:07:54Z',
    '/contact/': '2026-12-24T04:09:16Z',
  } as Record<string, string>,
};

export function getOrgNode() {
  return {
    '@type': 'Organization',
    '@id': SITE_META.orgId,
    name: SITE_META.brand,
    url: SITE_META.origin,
    email: SITE_META.email,
    description: SITE_META.tagline,
    logo: {
      '@type': 'ImageObject',
      url: SITE_META.logoUrl,
      width: 512,
      height: 512,
    },
  };
}

export function formatEmcDate(d: Date): string {
  return new Intl.DateTimeFormat('en-GB', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    timeZone: 'UTC',
  }).format(d);
}
