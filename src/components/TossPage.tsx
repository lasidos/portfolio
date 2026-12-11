import { useEffect, useRef, useState } from 'react';
import './TossPage.css';
import { person } from '@person';
import type { Locale } from '../persons/types';
import { LOCALES, UI, detectLocale, localized, saveLocale } from '../lib/i18n';
import { Flag } from './Flag';

const BASE = import.meta.env.BASE_URL;
const { meta } = person;
const AVAILABLE: Locale[] = ['ko', ...((Object.keys(person.locales ?? {}) as Locale[]))];

const asset = (file: string) => `${BASE}${encodeURIComponent(file)}`;
const DOC_FONT = `${BASE}fonts/NanumGothic-digits-subset.ttf`;
/** 기간이 적힌 PDF는 클릭 시점의 날짜로 다시 써서 내려받게 한다. */
const docLinkProps = (file: string | undefined) => {
  if (!file) return {};
  const href = asset(file);
  if (!meta.files.autoDuration) return { href, download: true as const };
  return {
    href,
    download: file,
    onClick: (e: React.MouseEvent) => {
      e.preventDefault();
      // PDF 라이브러리는 클릭할 때만 불러와 첫 화면 용량을 늘리지 않는다.
      void import('../lib/docPdf').then((m) => m.downloadDocPdf(href, DOC_FONT, file));
    },
  };
};
const EMAIL = meta.email;

const siteHost = (() => {
  try {
    return new URL(meta.siteUrl).host;
  } catch {
    return meta.siteUrl;
  }
})();

/** {강조} 구문을 포인트 컬러 span으로 바꾼다. */
function renderLine(line: string) {
  return line.split(/(\{[^}]*\})/).map((part, i) =>
    part.startsWith('{') && part.endsWith('}') ? (
      <span key={i} style={{ color: '#3182f6' }}>
        {part.slice(1, -1)}
      </span>
    ) : (
      part
    )
  );
}

/** 배열 한 칸 = 한 줄. 줄 사이에 <br /> 을 넣는다. */
function renderHeadline(lines: string[]) {
  return lines.map((line, i) => (
    <span key={i}>
      {renderLine(line)}
      {i < lines.length - 1 && <br />}
    </span>
  ));
}

function scrollTo(id: string) {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });
}

export function TossPage() {
  const [showAll, setShowAll] = useState(false);
  const [lang, setLang] = useState<Locale>(() => detectLocale(AVAILABLE));
  const [langOpen, setLangOpen] = useState(false);
  const L = localized(person, lang);
  /** 선택한 언어의 문서가 있으면 그 파일, 없으면 기본(한국어) 파일 */
  const fileOf = (kind: 'resume' | 'career' | 'portfolio') =>
    (lang !== 'ko' ? meta.files.localized?.[lang]?.[kind] : undefined) ?? meta.files[kind];
  const RESUME = fileOf('career');
  const ILRYEOK = fileOf('resume');
  const PORTFOLIO = fileOf('portfolio');
  const ui = UI[lang];
  const { hero, work, about, career, contact } = L;
  const links =
    contact.links ??
    [
      meta.githubUrl ? { label: 'GitHub', value: meta.githubHandle ?? meta.githubUrl, href: meta.githubUrl } : null,
      { label: 'Email', value: EMAIL, href: `mailto:${EMAIL}` },
      { label: 'Portfolio', value: siteHost, href: BASE },
    ].filter((l): l is { label: string; value: string; href: string } => l !== null);

  const changeLang = (next: Locale) => {
    setLang(next);
    saveLocale(next);
    setLangOpen(false);
  };

  useEffect(() => {
    document.documentElement.lang = lang;
    document.title = L.seo.title;
    document.querySelector('meta[name="description"]')?.setAttribute('content', L.seo.description);
  }, [lang, L.seo.title, L.seo.description]);

  useEffect(() => {
    if (!langOpen) return;
    const close = (e: MouseEvent) => {
      if (!(e.target as HTMLElement).closest('.tp-lang')) setLangOpen(false);
    };
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && setLangOpen(false);
    document.addEventListener('mousedown', close);
    document.addEventListener('keydown', esc);
    return () => {
      document.removeEventListener('mousedown', close);
      document.removeEventListener('keydown', esc);
    };
  }, [langOpen]);
  const projects = work.items;
  const visibleProjects = showAll ? projects : projects.slice(0, 4);
  const fifthRef = useRef<HTMLElement>(null);

  useEffect(() => {
    if (showAll && fifthRef.current) {
      fifthRef.current.focus({ preventScroll: true });
      fifthRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }, [showAll]);

  return (
    <div className="tp">
      {/* Header */}
      <header className="tp-header">
        <div className="tp-brandwrap">
          {AVAILABLE.length > 1 && (
            <div className="tp-lang">
              <button
                type="button"
                className="tp-lang-btn"
                aria-haspopup="listbox"
                aria-expanded={langOpen}
                aria-label={`${ui.language}: ${LOCALES.find((x) => x.code === lang)?.label}`}
                onClick={() => setLangOpen((v) => !v)}
              >
                <Flag locale={lang} />
                <span className="tp-lang-caret" aria-hidden="true">▾</span>
              </button>
              {langOpen && (
                <ul className="tp-lang-menu" role="listbox" aria-label={ui.language}>
                  {LOCALES.filter((x) => AVAILABLE.includes(x.code)).map((x) => (
                    <li key={x.code} role="option" aria-selected={x.code === lang}>
                      <button type="button" className={x.code === lang ? 'active' : ''} onClick={() => changeLang(x.code)}>
                        <Flag locale={x.code} size={18} />
                        {x.label}
                      </button>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          )}
          <button className="tp-brand" style={{ background: 'none', border: 'none', cursor: 'pointer' }} onClick={() => scrollTo('top')}>{L.name}</button>
        </div>
        <nav className="tp-nav">
          <button className="tp-nav-link" onClick={() => scrollTo('work')}>{ui.navWork}</button>
          <button className="tp-nav-link" onClick={() => scrollTo('about')}>{ui.navAbout}</button>
          <button className="tp-nav-link" onClick={() => scrollTo('career')}>{ui.navCareer}</button>
          <button className="tp-nav-cta" onClick={() => scrollTo('contact')}>{ui.navContact}</button>
        </nav>
      </header>

      {/* Hero */}
      <section id="top" style={{ padding: '84px 0 96px' }}>
        <h1 className="tp-h1" style={{ fontSize: 62, fontWeight: 800, lineHeight: 1.28, letterSpacing: '-0.035em', margin: '0 0 28px' }}>
          {renderHeadline(hero.headline)}
        </h1>
        <p style={{ fontSize: 20, lineHeight: 1.65, color: '#4e5968', margin: '0 0 40px', maxWidth: '32em' }}>
          {hero.subtitle}
        </p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, marginBottom: 56 }}>
          <button className="tp-btn tp-btn-primary" style={{ border: 'none', cursor: 'pointer' }} onClick={() => scrollTo('work')}>{ui.viewWork}</button>
          {RESUME && <a className="tp-btn tp-btn-soft" {...docLinkProps(RESUME)}>{ui.downloadCareer}</a>}
        </div>
        <div className="tp-g3" style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12 }}>
          {hero.stats.map((s, i) => (
            <div key={i} style={{ background: '#f9fafb', borderRadius: 20, padding: '26px 24px' }}>
              <div style={{ fontSize: 34, fontWeight: 800, letterSpacing: '-0.04em', color: '#191f28' }}>{s.value}</div>
              <div style={{ fontSize: 15, fontWeight: 500, color: '#8b95a1', marginTop: 6 }}>{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Work */}
      <section id="work" style={{ padding: '40px 0 96px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', gap: 24, marginBottom: 40, flexWrap: 'wrap' }}>
          <div>
            <p style={{ fontSize: 15, fontWeight: 700, color: '#3182f6', margin: '0 0 12px' }}>{work.eyebrow}</p>
            <h2 style={{ fontSize: 40, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.32, margin: 0 }}>
              {renderHeadline(work.heading)}
            </h2>
          </div>
          {projects.length > 4 && (
            <button
              type="button"
              className="tp-more"
              onClick={() => setShowAll((v) => !v)}
            >
              {showAll ? ui.showLess : ui.showMore(projects.length - 4)}
              <span style={{ fontSize: 13 }}>{showAll ? '‹' : '›'}</span>
            </button>
          )}
        </div>
        <div className="tp-g2" style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 16 }}>
          {visibleProjects.map((p, i) => (
            <article
              key={i}
              className="tp-card tp-rv"
              ref={i === 4 ? fifthRef : undefined}
              tabIndex={i === 4 ? -1 : undefined}
              style={{ scrollMarginTop: 88, outline: 'none' }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
                <span style={{ fontSize: 13, fontWeight: 700, color: '#8b95a1', background: '#f2f4f6', padding: '6px 12px', borderRadius: 999 }}>{p.role}</span>
                <span style={{ fontSize: 13, fontWeight: 600, color: '#b0b8c1' }}>{p.period}</span>
              </div>
              <h3 style={{ fontSize: 24, fontWeight: 800, letterSpacing: '-0.03em', lineHeight: 1.35, margin: '0 0 12px' }}>{p.title}</h3>
              <p style={{ fontSize: 16, lineHeight: 1.7, color: '#4e5968', margin: '0 0 24px', flex: 1 }}>{p.body}</p>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10, marginBottom: 20 }}>
                {p.stats.map((s, j) => (
                  <div key={j} style={{ background: '#f9fafb', borderRadius: 16, padding: '18px 20px' }}>
                    <div style={{ fontSize: 'clamp(19px, 2vw, 26px)', fontWeight: 800, letterSpacing: '-0.04em', color: '#3182f6', whiteSpace: 'nowrap' }}>{s.value}</div>
                    <div style={{ fontSize: 14, fontWeight: 500, color: '#8b95a1', marginTop: 4 }}>{s.label}</div>
                  </div>
                ))}
              </div>
              <div style={{ display: 'flex', flexWrap: 'wrap', alignContent: 'flex-start', gap: 6, minHeight: 74 }}>
                {p.stack.map((t) => (
                  <span key={t} style={{ fontSize: 13, fontWeight: 600, color: '#6b7684', background: '#f2f4f6', padding: '6px 11px', borderRadius: 8 }}>{t}</span>
                ))}
              </div>
            </article>
          ))}
        </div>
      </section>

      {/* About */}
      <section id="about" style={{ padding: '40px 0 96px' }}>
        <p style={{ fontSize: 15, fontWeight: 700, color: '#3182f6', margin: '0 0 12px' }}>{about.eyebrow}</p>
        <h2 style={{ fontSize: 40, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.32, margin: '0 0 16px' }}>
          {renderHeadline(about.heading)}
        </h2>
        <p style={{ fontSize: 19, lineHeight: 1.7, color: '#4e5968', margin: '0 0 44px', maxWidth: '34em' }}>
          {about.lead}
        </p>
        <div className="tp-g3" style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12, marginBottom: 56 }}>
          {about.strengths.map((s) => (
            <div key={s.no} className="tp-rv" style={{ background: '#f9fafb', borderRadius: 24, padding: 30 }}>
              <div style={{ width: 40, height: 40, borderRadius: 12, background: '#e8f3ff', color: '#3182f6', fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: 20 }}>{s.no}</div>
              <h3 style={{ fontSize: 19, fontWeight: 700, letterSpacing: '-0.03em', margin: '0 0 10px' }}>{s.title}</h3>
              <p style={{ fontSize: 15, lineHeight: 1.7, color: '#6b7684', margin: 0 }}>{s.body}</p>
            </div>
          ))}
        </div>
        <div style={{ background: '#fff', border: '1px solid #f2f4f6', borderRadius: 24, padding: '12px 32px' }}>
          {about.stackGroups.map((g, i) => (
            <div key={g.label} className="tp-row" style={{ display: 'grid', gridTemplateColumns: '130px 1fr', gap: 24, alignItems: 'baseline', padding: '22px 0', borderBottom: i === about.stackGroups.length - 1 ? 'none' : '1px solid #f2f4f6' }}>
              <span style={{ fontSize: 15, fontWeight: 700, color: '#8b95a1' }}>{g.label}</span>
              <span style={{ fontSize: 16, fontWeight: 500, color: '#333d4b', lineHeight: 1.6 }}>{g.items}</span>
            </div>
          ))}
        </div>
      </section>

      {/* Career */}
      <section id="career" style={{ padding: '40px 0 96px' }}>
        <p style={{ fontSize: 15, fontWeight: 700, color: '#3182f6', margin: '0 0 12px' }}>{career.eyebrow}</p>
        <h2 style={{ fontSize: 40, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.32, margin: '0 0 40px' }}>{renderHeadline(career.heading)}</h2>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {career.items.map((c, i) => (
            <div key={i} className="tp-rv tp-row" style={{ display: 'grid', gridTemplateColumns: '220px 1fr', gap: 28, background: '#f9fafb', borderRadius: 24, padding: '30px 32px' }}>
              <div>
                <div style={{ fontSize: 15, fontWeight: 700, color: '#3182f6' }}>{c.period}</div>
                <div style={{ fontSize: 15, fontWeight: 500, color: '#8b95a1', marginTop: 4 }}>{c.org}</div>
              </div>
              <div>
                <h3 style={{ fontSize: 20, fontWeight: 700, letterSpacing: '-0.03em', margin: '0 0 10px' }}>{c.role}</h3>
                <p style={{ fontSize: 16, lineHeight: 1.7, color: '#4e5968', margin: 0 }}>{c.body}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Contact */}
      <section id="contact" className="tp-contact" style={{ background: '#191f28', borderRadius: 32, padding: '72px 56px', marginTop: 24 }}>
        <h2 style={{ fontSize: 42, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.32, color: '#fff', margin: '0 0 16px' }}>
          {renderHeadline(contact.heading)}
        </h2>
        <p style={{ fontSize: 18, lineHeight: 1.7, color: '#8b95a1', margin: '0 0 36px' }}>{contact.lead}</p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, marginBottom: 56 }}>
          <a className="tp-btn tp-cbtn tp-btn-dark-primary" href={`mailto:${EMAIL}`}>{ui.sendEmail}</a>
          {ILRYEOK && <a className="tp-btn tp-cbtn tp-btn-dark-ghost" {...docLinkProps(ILRYEOK)}>{ui.resumePdf}</a>}
          {PORTFOLIO && <a className="tp-btn tp-cbtn tp-btn-dark-ghost" {...docLinkProps(PORTFOLIO)}>{ui.portfolioPdf}</a>}
          {RESUME && <a className="tp-btn tp-cbtn tp-btn-dark-ghost" {...docLinkProps(RESUME)}>{ui.careerPdf}</a>}
        </div>
        <div className="tp-g3" style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12 }}>
          {links.map((l) => (
            <a key={l.label} className="tp-clink" href={l.href} target="_blank" rel="noopener noreferrer" style={{ background: 'rgba(255,255,255,.06)', borderRadius: 18, padding: '22px 24px', display: 'block' }}>
              <div style={{ fontSize: 14, fontWeight: 600, color: '#8b95a1' }}>{l.label}</div>
              <div style={{ fontSize: 17, fontWeight: 700, color: '#fff', marginTop: 6, wordBreak: 'break-all' }}>{l.value}</div>
            </a>
          ))}
        </div>
        <p style={{ fontSize: 14, color: '#6b7684', margin: '56px 0 0' }}>{contact.copyright}</p>
      </section>
    </div>
  );
}
