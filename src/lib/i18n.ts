import type { Locale, PersonData, PersonLocale } from '../persons/types';

export const LOCALES: { code: Locale; label: string }[] = [
  { code: 'ko', label: '한국어' },
  { code: 'en', label: 'English' },
  { code: 'ja', label: '日本語' },
];

/** 화면 고정 문구(버튼·메뉴). 인물과 무관한 공통 문구. */
export interface Ui {
  navWork: string;
  navAbout: string;
  navCareer: string;
  navContact: string;
  viewWork: string;
  downloadCareer: string;
  showLess: string;
  showMore: (n: number) => string;
  sendEmail: string;
  resumePdf: string;
  portfolioPdf: string;
  careerPdf: string;
  language: string;
}

export const UI: Record<Locale, Ui> = {
  ko: {
    navWork: '프로젝트', navAbout: '소개', navCareer: '경력', navContact: '연락하기',
    viewWork: '프로젝트 보기', downloadCareer: '경력기술서 받기',
    showLess: '접기', showMore: (n) => `프로젝트 ${n}개 더보기`,
    sendEmail: '이메일 보내기', resumePdf: '이력서 PDF', portfolioPdf: '포트폴리오 PDF', careerPdf: '경력기술서 PDF',
    language: '언어',
  },
  en: {
    navWork: 'Projects', navAbout: 'About', navCareer: 'Career', navContact: 'Contact',
    viewWork: 'View projects', downloadCareer: 'Download career details',
    showLess: 'Show less', showMore: (n) => `Show ${n} more project${n === 1 ? '' : 's'}`,
    sendEmail: 'Send email', resumePdf: 'Resume PDF', portfolioPdf: 'Portfolio PDF', careerPdf: 'Career details PDF',
    language: 'Language',
  },
  ja: {
    navWork: 'プロジェクト', navAbout: '紹介', navCareer: '経歴', navContact: 'お問い合わせ',
    viewWork: 'プロジェクトを見る', downloadCareer: '職務経歴書をダウンロード',
    showLess: '閉じる', showMore: (n) => `プロジェクトをあと${n}件表示`,
    sendEmail: 'メールを送る', resumePdf: '履歴書 PDF', portfolioPdf: 'ポートフォリオ PDF', careerPdf: '職務経歴書 PDF',
    language: '言語',
  },
};

const STORAGE_KEY = 'portfolio-lang';

export function detectLocale(available: Locale[]): Locale {
  try {
    const saved = localStorage.getItem(STORAGE_KEY) as Locale | null;
    if (saved && available.includes(saved)) return saved;
  } catch {
    /* 저장소를 못 쓰는 환경 */
  }
  const nav = ((typeof navigator !== 'undefined' && navigator.language) || 'ko').slice(0, 2) as Locale;
  return available.includes(nav) ? nav : 'ko';
}

export function saveLocale(l: Locale) {
  try {
    localStorage.setItem(STORAGE_KEY, l);
  } catch {
    /* 무시 */
  }
}

function merge<T>(base: T, over: unknown): T {
  if (over === undefined || over === null) return base;
  if (Array.isArray(base)) {
    const o = over as unknown[];
    return base.map((b, i) => merge(b, o[i])) as unknown as T;
  }
  if (base && typeof base === 'object') {
    const out: Record<string, unknown> = { ...(base as Record<string, unknown>) };
    for (const k of Object.keys(over as object)) {
      out[k] = merge((base as Record<string, unknown>)[k], (over as Record<string, unknown>)[k]);
    }
    return out as T;
  }
  return over as T;
}

/** 언어별 본문. ko 이거나 번역이 없으면 원본을 그대로 돌려준다. */
export function localized(person: PersonData, locale: Locale) {
  const loc: PersonLocale | undefined = locale === 'ko' ? undefined : person.locales?.[locale];
  return {
    name: loc?.name ?? person.meta.name,
    seo: { ...person.meta.seo, ...(loc?.seo ?? {}) },
    hero: merge(person.hero, loc?.hero),
    work: merge(person.work, loc?.work),
    about: merge(person.about, loc?.about),
    career: merge(person.career, loc?.career),
    contact: merge(person.contact, loc?.contact),
  };
}
