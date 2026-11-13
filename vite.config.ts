import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { DEFAULT_PERSON, isPersonId, persons } from './src/persons/registry';

const dirname = path.dirname(fileURLToPath(import.meta.url));

// 빌드 대상 인물: VITE_PERSON=<id> npm run build
const personId = process.env.VITE_PERSON ?? DEFAULT_PERSON;
if (!isPersonId(personId)) {
  throw new Error(
    `VITE_PERSON="${personId}" 은(는) 등록되지 않은 인물입니다. 사용 가능: ${Object.keys(persons).join(', ')}`
  );
}
const { meta } = persons[personId];

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** index.html 의 <!--SEO--> 자리에 인물별 메타/OG/JSON-LD 를 주입한다. */
function personSeo(): Plugin {
  const ogImageUrl = `${meta.siteUrl}${meta.ogImage}`;
  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Person',
    name: meta.name,
    alternateName: meta.nameEn,
    jobTitle: meta.jobTitle,
    email: `mailto:${meta.email}`,
    url: meta.siteUrl,
    ...(meta.githubUrl ? { sameAs: [meta.githubUrl] } : {}),
    knowsAbout: meta.seo.knowsAbout,
  };

  const head = `<title>${esc(meta.seo.title)}</title>
    <meta name="description" content="${esc(meta.seo.description)}" />
    <meta name="keywords" content="${esc(meta.seo.keywords)}" />
    <meta name="author" content="${esc(`${meta.name} (${meta.nameEn})`)}" />
    <meta name="robots" content="index, follow" />
    <link rel="canonical" href="${esc(meta.siteUrl)}" />

    <!-- Open Graph -->
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="${esc(meta.seo.siteName)}" />
    <meta property="og:title" content="${esc(meta.seo.ogTitle)}" />
    <meta property="og:description" content="${esc(meta.seo.ogDescription)}" />
    <meta property="og:url" content="${esc(meta.siteUrl)}" />
    <meta property="og:locale" content="${esc(meta.ogLocale)}" />
    <meta property="og:image" content="${esc(ogImageUrl)}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:alt" content="${esc(meta.seo.ogImageAlt)}" />

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="${esc(meta.seo.ogTitle)}" />
    <meta name="twitter:description" content="${esc(meta.seo.twitterDescription)}" />
    <meta name="twitter:image" content="${esc(ogImageUrl)}" />

    <script type="application/ld+json">
      ${JSON.stringify(jsonLd, null, 2).replace(/\n/g, '\n      ')}
    </script>`;

  return {
    name: 'person-seo',
    transformIndexHtml(html) {
      return html
        .replace(/<html lang="[^"]*">/, `<html lang="${meta.htmlLang}">`)
        .replace('<!--SEO-->', head);
    },
  };
}

export default defineConfig({
  plugins: [react(), personSeo()],
  // 앱 번들에는 빌드 대상 인물의 데이터만 포함된다.
  resolve: {
    alias: { '@person': path.resolve(dirname, 'src/persons', personId) },
  },
  base: meta.basePath,
});
