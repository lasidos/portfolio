/**
 * 인물별 포트폴리오 데이터 스키마.
 * UI(TossPage)는 이 데이터만 읽어서 그리므로, 새 인물을 추가할 때 컴포넌트는 손대지 않는다.
 */

/** 여러 줄로 끊어 쓰는 제목. 배열 한 칸이 화면의 한 줄(<br />)이다. */
export type Headline = string[];

export interface PersonFiles {
  /** public/ 아래 실제 파일명. 없는 항목은 버튼이 렌더되지 않는다. */
  resume?: string;
  career?: string;
  /** true면 이력서·경력기술서·포트폴리오 PDF를 받을 때 기간 표기를 오늘 기준으로 다시 써서 내려받게 한다(src/lib/docPdf.ts 좌표 기준). */
  autoDuration?: boolean;
  /** 언어별 문서 파일명. 없는 문서는 기본(ko) 파일을 쓴다. */
  localized?: Partial<Record<'en' | 'ja', Pick<PersonFiles, 'resume' | 'career' | 'portfolio'>>>;
  portfolio?: string;
}

export interface PersonSeo {
  /** <title> */
  title: string;
  description: string;
  keywords: string;
  siteName: string;
  ogTitle: string;
  ogDescription: string;
  ogImageAlt: string;
  twitterDescription: string;
  /** JSON-LD Person.knowsAbout */
  knowsAbout: string[];
}

export interface PersonMeta {
  id: string;
  name: string;
  nameEn: string;
  /** JSON-LD jobTitle */
  jobTitle: string;
  email: string;
  githubUrl?: string;
  githubHandle?: string;
  /** 배포 사이트 절대 URL (canonical/og:url). 끝에 / 포함 */
  siteUrl: string;
  /** vite base. 끝에 / 포함 */
  basePath: string;
  /** public/ 기준 OG 이미지 파일명. 없으면 og:image 태그를 넣지 않는다. */
  ogImage?: string;
  htmlLang: string;
  ogLocale: string;
  files: PersonFiles;
  seo: PersonSeo;
}

export interface HeroSection {
  /** {강조} 로 감싼 부분이 포인트 컬러로 표시된다. */
  headline: Headline;
  subtitle: string;
  stats: { value: string; label: string }[];
}

export interface ProjectCard {
  role: string;
  period: string;
  title: string;
  body: string;
  stats: { value: string; label: string }[];
  stack: string[];
}

export interface WorkSection {
  eyebrow: string;
  heading: Headline;
  items: ProjectCard[];
}

export interface AboutSection {
  eyebrow: string;
  heading: Headline;
  lead: string;
  strengths: { no: string; title: string; body: string }[];
  stackGroups: { label: string; items: string }[];
}

export interface CareerSection {
  eyebrow: string;
  heading: Headline;
  items: { period: string; org: string; role: string; body: string }[];
}

export interface ContactSection {
  heading: Headline;
  lead: string;
  copyright: string;
  /** 하단 링크 카드. 생략하면 meta의 GitHub/Email/사이트로 자동 구성한다. */
  links?: { label: string; value: string; href: string }[];
}

export interface PersonData {
  meta: PersonMeta;
  hero: HeroSection;
  work: WorkSection;
  about: AboutSection;
  career: CareerSection;
  contact: ContactSection;
  /** 다국어. 없는 언어는 본문(ko)으로 보인다. */
  locales?: Partial<Record<'en' | 'ja', PersonLocale>>;
}

/** 화면 언어. 기본(ko)은 PersonData 본문이고, 나머지는 locales 로 덮어쓴다. */
export type Locale = 'ko' | 'en' | 'ja';

type DeepPartial<T> = T extends (infer U)[]
  ? DeepPartial<U>[]
  : T extends object
    ? { [K in keyof T]?: DeepPartial<T[K]> }
    : T;

/**
 * 언어별 덮어쓰기 데이터. 글자만 바꾸고 기술 스택·링크·파일 같은 값은 본문(ko)을 그대로 쓴다.
 * 배열은 같은 순서의 항목끼리 합쳐진다(항목 수는 본문과 같아야 한다).
 */
export type PersonLocale = DeepPartial<Pick<PersonData, 'hero' | 'work' | 'about' | 'career' | 'contact'>> & {
  /** 헤더에 표시하는 이름 */
  name?: string;
  seo?: { title?: string; description?: string };
};
