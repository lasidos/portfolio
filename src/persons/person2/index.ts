import type { PersonData } from '../types';

/**
 * TODO: 실제 이력 정보로 교체 — 현재는 구조 확인용 플레이스홀더.
 * 이력서/경력기술서 파일을 받으면 이 파일 내용만 바꾸면 된다(컴포넌트 수정 불필요).
 */
export const person: PersonData = {
  meta: {
    id: 'person2',
    name: '홍길동',
    nameEn: 'Hong Gildong',
    jobTitle: '개발자',
    email: 'example@example.com',
    siteUrl: 'https://example.github.io/portfolio/',
    basePath: '/portfolio/',
    ogImage: 'og.png',
    htmlLang: 'ko',
    ogLocale: 'ko_KR',
    files: {},
    seo: {
      title: '홍길동 | 개발자 포트폴리오',
      description: '홍길동의 개발자 포트폴리오.',
      keywords: '홍길동, 개발자, 포트폴리오, 이력서, 경력기술서',
      siteName: '홍길동 포트폴리오',
      ogTitle: '홍길동 | 개발자 포트폴리오',
      ogDescription: '홍길동의 개발자 포트폴리오.',
      ogImageAlt: '홍길동 포트폴리오',
      twitterDescription: '홍길동의 개발자 포트폴리오.',
      knowsAbout: [],
    },
  },

  hero: {
    headline: ['한 줄 헤드라인,', '{강조}는 중괄호로 표시합니다.'],
    subtitle: '경력 요약 문장이 들어갑니다.',
    stats: [
      { value: '0년', label: '실무 경력' },
      { value: '0+', label: '참여 프로젝트' },
      { value: '-', label: '주 포지션' },
    ],
  },

  work: {
    eyebrow: 'Selected Work',
    heading: ['만든 것들과,', '그래서 달라진 경험'],
    items: [
      {
        role: 'Back-End',
        period: '-',
        title: '프로젝트명',
        body: '프로젝트 설명이 들어갑니다.',
        stats: [
          { value: '-', label: '지표 1' },
          { value: '-', label: '지표 2' },
        ],
        stack: ['Stack'],
      },
    ],
  },

  about: {
    eyebrow: 'About',
    heading: ['소개 제목'],
    lead: '한 줄 소개가 들어갑니다.',
    strengths: [
      { no: '01', title: '강점 1', body: '설명' },
      { no: '02', title: '강점 2', body: '설명' },
      { no: '03', title: '강점 3', body: '설명' },
    ],
    stackGroups: [
      { label: 'Frontend', items: '-' },
      { label: 'Backend', items: '-' },
      { label: 'Data · 실시간', items: '-' },
      { label: 'AI · Infra', items: '-' },
    ],
  },

  career: {
    eyebrow: 'Career',
    heading: ['지나온 자리'],
    items: [
      { period: '-', org: '회사명', role: '직무', body: '담당 업무 설명이 들어갑니다.' },
    ],
  },

  contact: {
    heading: ['같이 만들 것이 있다면', '편하게 알려주세요'],
    lead: '보통 하루 안에 답장 드려요.',
    copyright: '© 2026. 홍길동',
  },
};
