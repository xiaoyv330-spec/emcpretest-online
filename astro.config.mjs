import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://emcpretest.online',
  trailingSlash: 'always',
  build: {
    format: 'directory',
  },
});
