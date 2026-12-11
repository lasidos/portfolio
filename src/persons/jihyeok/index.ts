import type { PersonData } from '../types';
import { makeLocales } from './locales';

/** 경력 시작(애드인스토어 입사)부터 오늘까지의 만 연차. 빌드·접속 시점에 자동 계산된다. */
const CAREER_START = { year: 2010, month: 9 };
const now = new Date();
const YEARS =
  now.getFullYear() - CAREER_START.year - (now.getMonth() + 1 < CAREER_START.month ? 1 : 0);
/** 검색·공유 미리보기용. 빌드 때 HTML에 고정되므로 정확한 연차 대신 5년 단위 "N년 이상"을 쓴다. */
const YEARS_SEO = Math.floor(YEARS / 5) * 5;

export const person: PersonData = {
  meta: {
    id: 'jihyeok',
    name: '유지혁',
    nameEn: 'Yu Jihyeok',
    jobTitle: '풀스택 개발자',
    email: 'lasidos@naver.com',
    githubUrl: 'https://github.com/lasidos',
    githubHandle: '@lasidos',
    siteUrl: 'https://lasidos.github.io/portfolio/',
    basePath: '/portfolio/',
    ogImage: 'og.png',
    htmlLang: 'ko',
    ogLocale: 'ko_KR',
    files: {
      resume: '이력서_20261113.pdf',
      career: '경력기술서_유지혁.pdf',
      autoDuration: true,
      localized: {
        en: { resume: 'Resume_YuJihyeok_en.pdf', career: 'Career_YuJihyeok_en.pdf', portfolio: 'Portfolio_YuJihyeok_en.pdf' },
        ja: { resume: 'Resume_YuJihyeok_ja.pdf', career: 'Career_YuJihyeok_ja.pdf', portfolio: 'Portfolio_YuJihyeok_ja.pdf' },
      },
      portfolio: '포트폴리오_유지혁.pdf',
    },
    seo: {
      title: '유지혁 | 풀스택 개발자 포트폴리오',
      description:
        `${YEARS_SEO}년 이상 경력의 풀스택 개발자 유지혁의 포트폴리오. Kafka·WebSocket 기반 실시간 데이터 플랫폼 개발·운영과 AI 활용 개발, 직접 기획·출시·운영한 서비스들을 소개합니다.`,
      keywords:
        '유지혁, 풀스택 개발자, 포트폴리오, Java, C#, ASP.NET, Spring Boot, Next.js, Kafka, 실시간 데이터, 이력서, 경력기술서',
      siteName: '유지혁 포트폴리오',
      ogTitle: '유지혁 | 풀스택 개발자 포트폴리오',
      ogDescription:
        `${YEARS_SEO}년 이상 경력 · 실시간 데이터 플랫폼(Kafka·WebSocket) & AI 활용 풀스택. 아이디어를 직접 출시되는 제품으로 만들어 온 개발자.`,
      ogImageAlt: '유지혁 — 화면부터 서버까지, 혼자서도 끝까지 만듭니다.',
      twitterDescription: `${YEARS_SEO}년 이상 경력 · 실시간 데이터 플랫폼 & AI 활용 풀스택 개발자 포트폴리오`,
      knowsAbout: ['Java', 'C#', 'ASP.NET', 'Spring Boot', 'Next.js', 'Kafka', 'WebSocket', '실시간 데이터', 'AI Native'],
    },
  },

  hero: {
    headline: ['화면부터 서버까지,', '혼자서도 {끝까지} 만듭니다.'],
    subtitle:
      `${YEARS}년간 제조·웹 서비스·업무 자동화 분야에서 시스템을 설계부터 운영까지 맡았고, AI를 파트너 삼아 아이디어를 실제 출시되는 제품으로 만들어 왔습니다.`,
    stats: [
      { value: `${YEARS}년+`, label: '실무 경력' },
      { value: '7종', label: '직접 기획·개발한 서비스' },
      { value: 'AI Native', label: '풀스택' },
    ],
  },

  work: {
    eyebrow: 'Selected Work',
    heading: ['만든 것들과,', '그래서 달라진 경험'],
    items: [
      {
        role: 'Full-Stack',
        period: '2025 — 현재',
        title: '제조 빅데이터 플랫폼 (BDP-SCM)',
        body: '설비·공정·생산·품질·알람을 실시간으로 통합 관리하는 제조 빅데이터 플랫폼을 풀스택으로 개발·운영했어요. 조회 쿼리를 개선하고 실시간 데이터 전송(SSE)으로 1초 단위 상태 갱신을 구현했습니다.',
        stats: [
          { value: '3~5초 → 0.2초', label: '핵심 조회 응답' },
          { value: '20~30초 → 2.4초', label: '이력 조회' },
        ],
        stack: ['Java', 'Spring Boot', 'Next.js', 'MariaDB', 'Kafka', 'WebSocket', 'GCP', 'Jenkins'],
      },
      {
        role: 'Full-Stack',
        period: '2026',
        title: 'MES 인터페이스 · 데이터마트',
        body: '회사 업무로 MES 인터페이스(수신 데이터 전송 로직·모니터링 화면)와 데이터마트 메타 조회 시스템을 신규 개발했어요. Docker·Jenkins 배포 환경에서 Spring Boot와 Next.js로 서버와 화면을 함께 만들었습니다.',
        stats: [
          { value: '2건', label: '신규 개발' },
          { value: 'Docker·Jenkins', label: '배포 환경' },
        ],
        stack: ['Java', 'Spring Boot', 'Next.js', 'PostgreSQL', 'Docker', 'Jenkins'],
      },
      {
        role: 'Full-Stack',
        period: '2026 — 현재',
        title: '단지노트 · 부동산 정보 앱',
        body: '기획부터 배포까지 혼자 만들어 iOS·Android·Web 앱으로 개발·출시·운영하고 있어요. AI를 오케스트레이션해 개발 속도와 품질을 동시에 끌어올렸습니다.',
        stats: [
          { value: 'iOS·Android', label: '정식 출시' },
          { value: '단독', label: '기획 ~ 운영' },
        ],
        stack: ['TypeScript', 'Node.js', 'React', 'REST API'],
      },
      {
        role: 'Data',
        period: '개인 프로젝트',
        title: 'PreopenKR · 금융 데이터 파이프라인',
        body: '프랑크푸르트 상장 한국 GDR의 야간 괴리율을 추적해요. 6종 품질 게이트로 이상을 감지하고, 2년 백테스트로 신호를 수치로 검증하는 데이터 파이프라인을 만들었습니다.',
        stats: [
          { value: '0.70', label: '백테스트 상관' },
          { value: '6종', label: '데이터 품질 게이트' },
        ],
        stack: ['Node.js', 'Express', 'Luxon', 'PWA'],
      },
      {
        role: 'Architecture',
        period: '개인 프로젝트',
        title: 'RoomDeck · 숙박 무인 관제 플랫폼',
        body: '관제·업주·관리자·투숙객 앱과 엣지 게이트웨이를 pnpm 모노레포로 구성했어요. NestJS 기반 REST·WebSocket·MQTT 브로커 어댑터로 실시간 관제 이벤트를 처리하고 k6로 부하를 검증했습니다. Docker Compose로 DB·캐시·MQTT·스토리지 인프라를 구성했습니다.',
        stats: [
          { value: '4앱 + GW', label: 'pnpm 모노레포' },
          { value: 'k6', label: '부하 테스트' },
        ],
        stack: ['NestJS', 'Prisma', 'WebSocket', 'MQTT', 'Docker'],
      },
      {
        role: 'AI',
        period: '개인 프로젝트',
        title: 'kakaoClaude · 카톡 Claude 챗봇',
        body: '카카오톡 오픈채팅 방별로 대화 컨텍스트를 분리·유지하는 Claude 챗봇 백엔드예요. Anthropic SDK로 프롬프트·응답을 처리하고 Express 세션으로 멀티룸 상태를 관리했습니다.',
        stats: [
          { value: 'Claude', label: 'Anthropic SDK' },
          { value: '방별', label: '컨텍스트 유지' },
        ],
        stack: ['Node.js', 'Express', 'Claude SDK'],
      },
      {
        role: 'AI',
        period: '개인 프로젝트',
        title: 'InsightForge · 다중 LLM 오케스트레이션',
        body: 'Claude·OpenAI를 목적에 맞게 선택·조합하는 LLM 오케스트레이션 앱이에요. 프롬프트 관리·응답 랭킹·토큰 비용 추적·모델 토론 모듈을 직접 설계했습니다.',
        stats: [
          { value: 'Claude+OpenAI', label: '멀티 프로바이더' },
          { value: '비용·랭킹', label: 'LLM 오케스트레이션' },
        ],
        stack: ['Next.js 15', 'TypeScript', 'Claude SDK', 'OpenAI'],
      },
      {
        role: 'Full-Stack',
        period: '개인 프로젝트',
        title: 'TripVoice · 여행 회화·도착알림 앱',
        body: '여행 회화·일정·위치 기반 도착 알림을 하나로 묶은 크로스플랫폼 앱을 기획·구현·배포했어요. AI로 회화 콘텐츠와 다국어 처리를 빠르게 구성했습니다.',
        stats: [
          { value: 'iOS·Android·Web', label: 'Capacitor' },
          { value: '실시간', label: '위치 도착 알림' },
        ],
        stack: ['Capacitor', 'Web SPA', 'Node.js'],
      },
      {
        role: 'Full-Stack',
        period: '2023 — 2024',
        title: '잡코리아 · 채용 플랫폼 운영',
        body: '대용량 트래픽의 채용 플랫폼 웹 서비스를 운영하며 AI 추천 알고리즘 개선에 참여하고 API 구조 정비와 쿼리(LINQ·Dapper) 개선으로 성능을 높였습니다. 온프레미스 서버와 VDI·로드밸런서 환경에서 Jennifer(APM)로 실시간 오류 로그를 분석했습니다.',
        stats: [
          { value: '대용량', label: '트래픽 운영' },
          { value: '성능', label: '쿼리 개선' },
        ],
        stack: ['C#', 'ASP.NET', 'MSSQL', 'LINQ', 'Dapper'],
      },
      {
        role: 'Full-Stack',
        period: '2021 — 2022',
        title: 'Smart36 OTP · 설치기사 앱',
        body: '구글 OTP·Windows 잠금화면 연동 인증 관리 웹과 쿠팡 설치기사 앱을 신규 개발했어요. ASP.NET·React Native·Android로 웹·API·모바일을 함께 구현했습니다.',
        stats: [
          { value: 'OTP', label: '보안 인증' },
          { value: '웹·API·앱', label: 'AOS · iOS' },
        ],
        stack: ['ASP.NET', 'React Native', 'Android', 'MSSQL'],
      },
      {
        role: 'Full-Stack',
        period: '2019 — 2020',
        title: '기후·대기 의사결정지원 시스템',
        body: '국립환경과학원 기후·대기 연구 데이터를 활용한 의사결정지원 시스템을 신규 개발했어요. 데이터 관리 DB 설계와 시각화, 다기관 요구사항 분석을 담당했습니다.',
        stats: [
          { value: '연구 DB', label: '설계' },
          { value: '시각화', label: '의사결정 지원' },
        ],
        stack: ['C#', 'Java', 'MSSQL', 'Android'],
      },
      {
        role: 'Team Lead',
        period: '2010 — 2019',
        title: 'RPA 업무 자동화 · 광고 CRM',
        body: '광고·영업 운영의 반복 업무를 자동화하는 RPA 데스크톱 앱을 약 9년간 직접 개발·운영했어요. 데이터 수집·가공 파이프라인을 구축하고 팀을 이끌었습니다.',
        stats: [
          { value: '약 9년', label: 'RPA 개발·운영' },
          { value: '파이프라인', label: '데이터 수집·가공' },
        ],
        stack: ['C#', 'MSSQL', 'Node.js', 'PHP'],
      },
    ],
  },

  about: {
    eyebrow: 'About',
    heading: ['6개월 뒤의 동료가', '읽을 것을 전제로 씁니다'],
    lead: '혼자 빨리 가는 것보다, 팀이 계속 굴릴 수 있는 코드를 남기는 쪽을 택해요.',
    strengths: [
      { no: '01', title: '경계를 넘어 원인까지', body: '화면에서 보이는 증상의 원인이 쿼리나 인프라에 있는 경우가 많아요. 레이어를 가리지 않고 끝까지 따라가 문제를 해결합니다.' },
      { no: '02', title: 'AI를 파트너로', body: 'Claude·Cursor를 단순 자동완성이 아니라 설계·검증 파트너로 오케스트레이션해요. 위임할 부분과 코드가 책임질 부분을 나눕니다.' },
      { no: '03', title: '운영까지 책임지기', body: '배포하고 끝내지 않아요. 이상 감지·모니터링·정합성 대사까지 만들어 새벽에 깨지 않는 시스템을 지향합니다.' },
    ],
    stackGroups: [
      { label: 'Frontend', items: 'React · React Native · TypeScript · Vite · PWA' },
      { label: 'Backend', items: 'Java · Spring Boot · C# · ASP.NET · Node.js · NestJS · Python' },
      { label: 'Data · 실시간', items: 'MariaDB · MSSQL · Oracle · PostgreSQL · Kafka · WebSocket · MQTT · Prisma' },
      { label: 'AI · Infra', items: 'Claude · OpenAI · Cursor · GCP · AWS · Docker · Jenkins · SAP JCo' },
      { label: 'Ops · 협업', items: 'Git · GitLab · SVN · Jira · Trello · Slack · Teams · Jennifer(APM)' },
    ],
  },

  career: {
    eyebrow: 'Career',
    heading: ['지나온 자리'],
    items: [
      { period: '2025.07 — 현재', org: '이우코퍼레이션 · 리드피플', role: 'Full-Stack Engineer', body: 'TCC Steel 제조 빅데이터 플랫폼(BDP-SCM)을 풀스택으로 개발·운영했습니다. 조회 성능 개선, 실시간 데이터 전송(SSE), 배치 스케줄러, SAP 연동을 담당했고, MES 인터페이스와 데이터마트도 신규 개발했습니다.' },
      { period: '2020 — 2025', org: '스마트삼육 · 엠아이에이치 · 텔레씽크 등', role: 'Full-stack Engineer', body: 'Smart36 OTP·설치기사 앱을 신규 개발하고, 잡코리아 등 대형 웹 서비스를 운영하며 API 구조 정비와 쿼리 개선으로 성능을 높였습니다.' },
      { period: '2016 — 2020', org: '퍼블릭애드 · 그린에코스 등', role: '앱 개발 · 팀 리딩', body: '광고 플랫폼 CRM·RPA와 환경부 과제를 팀을 이끌며 개발했습니다. 반복 업무 자동화와 데이터 수집·가공 파이프라인을 구축했습니다.' },
      { period: '2010 — 2016', org: '애드인스토어 · 화담미디어', role: '앱·웹 개발 · 팀 리딩', body: 'C#으로 RPA와 광고주 관리 CRM을 신규 개발하며 개발 커리어를 시작했습니다. 조직의 업무 흐름을 코드로 개선했습니다.' },
    ],
  },

  contact: {
    heading: ['같이 만들 것이 있다면', '편하게 알려주세요'],
    lead: '보통 하루 안에 답장 드려요.',
    copyright: '© 2026. 유지혁',
  },

  locales: makeLocales(YEARS, YEARS_SEO),
};
