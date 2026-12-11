import type { PersonLocale } from '../types';

/**
 * 영어·일본어 문구. 본문(index.ts, 한국어)의 사실만 옮기고 기술 스택·링크는 본문 값을 그대로 쓴다.
 * 배열은 본문과 같은 순서로 맞춰져 있다. 연차(years)는 접속 시점 계산값을 받는다.
 */
export function makeLocales(years: number, seoYears: number): { en: PersonLocale; ja: PersonLocale } {
  const en: PersonLocale = {
    name: 'Yu Jihyeok',
    seo: {
      title: 'Yu Jihyeok | Full-Stack Developer Portfolio',
      description: `Portfolio of Yu Jihyeok, a full-stack developer with ${seoYears}+ years of experience. Building and operating real-time data platforms on Kafka and WebSocket, AI-assisted development, and self-planned services shipped to the stores.`,
    },
    hero: {
      headline: ['From the screen to the server,', 'I build it all the way {through} on my own.'],
      subtitle: `For ${years} years I have owned systems from design to operation across manufacturing, web services and business automation, and with AI as my partner I have turned ideas into products that actually ship.`,
      stats: [
        { value: `${years}+ yrs`, label: 'Professional experience' },
        { value: '7', label: 'Services planned and built myself' },
        { value: 'AI Native', label: 'Full-stack' },
      ],
    },
    work: {
      eyebrow: 'Selected Work',
      heading: ['What I built,', 'and what changed because of it'],
      items: [
        {
          period: '2025 — Present',
          title: 'Manufacturing Big Data Platform (BDP-SCM)',
          body: 'Developed and operated, as a full-stack engineer, a manufacturing big data platform that manages equipment, process, production, quality and alarms in real time. Improved query performance and implemented 1-second status updates with server-sent events (SSE).',
          stats: [
            { value: '3–5 s → 0.2 s', label: 'Core query response' },
            { value: '20–30 s → 2.4 s', label: 'History query' },
          ],
        },
        {
          period: '2026',
          title: 'MES interface · Data mart',
          body: 'As company work, newly developed an MES interface (inbound data delivery logic and a monitoring screen) and a data-mart metadata lookup system. Built the server and screens together with Spring Boot and Next.js in a Docker and Jenkins deployment environment.',
          stats: [
            { value: '2 systems', label: 'Newly developed' },
            { value: 'Docker · Jenkins', label: 'Deployment environment' },
          ],
        },
        {
          period: '2026 — Present',
          title: 'Danjinote · Real-estate information app',
          body: 'Built it alone from planning to deployment, and developed, launched and now operate it as iOS, Android and web apps. Orchestrated AI to raise both development speed and quality.',
          stats: [
            { value: 'iOS · Android', label: 'Officially released' },
            { value: 'Solo', label: 'Planning to operation' },
          ],
        },
        {
          period: 'Personal project',
          title: 'PreopenKR · Financial data pipeline',
          body: 'Tracks the overnight premium/discount of Korean GDRs listed in Frankfurt. Built a data pipeline that flags anomalies with 6 quality gates and verifies the signal numerically with a 2-year backtest.',
          stats: [
            { value: '0.70', label: 'Backtest correlation' },
            { value: '6', label: 'Data quality gates' },
          ],
        },
        {
          period: 'Personal project',
          title: 'RoomDeck · Unmanned lodging control platform',
          body: 'Composed the control, owner, admin and guest apps plus an edge gateway as a pnpm monorepo. Handled real-time control events through NestJS REST, WebSocket and an MQTT broker adapter, and verified load with k6. Composed the database, cache, MQTT and storage infrastructure with Docker Compose.',
          stats: [
            { value: '4 apps + GW', label: 'pnpm monorepo' },
            { value: 'k6', label: 'Load testing' },
          ],
        },
        {
          period: 'Personal project',
          title: 'kakaoClaude · KakaoTalk Claude chatbot',
          body: 'A Claude chatbot backend that separates and keeps conversation context per KakaoTalk open-chat room. Handled prompts and responses with the Anthropic SDK and managed multi-room state with Express sessions.',
          stats: [
            { value: 'Claude', label: 'Anthropic SDK' },
            { value: 'Per room', label: 'Context kept' },
          ],
        },
        {
          period: 'Personal project',
          title: 'InsightForge · Multi-LLM orchestration',
          body: 'An LLM orchestration app that selects and combines Claude and OpenAI for each purpose. Designed prompt management, response ranking, token cost tracking and a model debate module myself.',
          stats: [
            { value: 'Claude + OpenAI', label: 'Multi-provider' },
            { value: 'Cost · ranking', label: 'LLM orchestration' },
          ],
        },
        {
          period: 'Personal project',
          title: 'TripVoice · Travel phrases and arrival alerts',
          body: 'Planned, built and deployed a cross-platform app that combines travel phrases, itineraries and location-based arrival alerts. Used AI to put together phrase content and multilingual handling quickly.',
          stats: [
            { value: 'iOS · Android · Web', label: 'Capacitor' },
            { value: 'Real-time', label: 'Location arrival alerts' },
          ],
        },
        {
          period: '2023 — 2024',
          title: 'JobKorea · Recruiting platform operations',
          body: 'Operated a high-traffic recruiting web service, took part in improving the AI recommendation algorithm, and raised performance by reorganizing the API structure and improving queries (LINQ, Dapper). Analyzed real-time error logs with Jennifer (APM) in an on-premises, VDI and load-balanced environment.',
          stats: [
            { value: 'High traffic', label: 'Operations' },
            { value: 'Performance', label: 'Query improvement' },
          ],
        },
        {
          period: '2021 — 2022',
          title: 'Smart36 OTP · Installer app',
          body: 'Newly developed an authentication management web service linked to Google OTP and the Windows lock screen, and the Coupang installer app. Built the web, API and mobile with ASP.NET, React Native and Android.',
          stats: [
            { value: 'OTP', label: 'Secure authentication' },
            { value: 'Web · API · App', label: 'AOS · iOS' },
          ],
        },
        {
          period: '2019 — 2020',
          title: 'Climate and air-quality decision support system',
          body: 'Newly developed a decision support system using climate and air-quality research data from the National Institute of Environmental Research. Responsible for the data management DB design, visualization, and requirements analysis across multiple institutions.',
          stats: [
            { value: 'Research DB', label: 'Design' },
            { value: 'Visualization', label: 'Decision support' },
          ],
        },
        {
          period: '2010 — 2019',
          title: 'RPA automation · Advertising CRM',
          body: 'Developed and operated RPA desktop apps that automate repetitive advertising and sales operations for about 9 years. Built data collection and processing pipelines and led the team.',
          stats: [
            { value: 'About 9 yrs', label: 'RPA development and operation' },
            { value: 'Pipelines', label: 'Data collection and processing' },
          ],
        },
      ],
    },
    about: {
      eyebrow: 'About',
      heading: ['I write on the assumption that', 'a teammate six months from now will read it'],
      lead: 'I would rather leave code a team can keep running than go fast alone.',
      strengths: [
        { title: 'Down to the root cause, across boundaries', body: 'The cause of a symptom you see on screen is often in a query or in infrastructure. I follow it through every layer until it is solved.' },
        { title: 'AI as a partner', body: 'I orchestrate Claude and Cursor not as autocomplete but as design and verification partners, splitting what to delegate from what the code must be responsible for.' },
        { title: 'Owning operations too', body: 'I do not stop at deployment. I build anomaly detection, monitoring and reconciliation, aiming for systems that do not wake you at dawn.' },
      ],
      stackGroups: [{}, {}, { label: 'Data · Real-time' }, { label: 'AI · Infra' }, { label: 'Ops · Collaboration' }],
    },
    career: {
      eyebrow: 'Career',
      heading: ['Where I have been'],
      items: [
        { period: '2025.07 — Present', org: 'Iwoo Corporation · LeadPeople', body: 'Developed and operated the TCC Steel manufacturing big data platform (BDP-SCM) as a full-stack engineer. Responsible for query performance improvement, real-time data delivery (SSE), a batch scheduler and SAP integration, and also newly developed an MES interface and a data mart.' },
        { period: '2020 — 2025', org: 'Smart 36 · MIAH · Telethink and others', body: 'Newly developed the Smart36 OTP and installer apps, and operated large web services such as JobKorea, improving performance by reorganizing API structure and improving queries.' },
        { period: '2016 — 2020', org: 'Public Ad · Green Eco and others', role: 'App development · Team lead', body: 'Led the team that developed advertising platform CRM/RPA and a Ministry of Environment project. Built automation of repetitive work and data collection and processing pipelines.' },
        { period: '2010 — 2016', org: 'Ad In Store · Hwadam Media', role: 'App · Web development · Team lead', body: 'Started my development career building RPA and an advertiser-management CRM in C#. Improved the organization’s workflow with code.' },
      ],
    },
    contact: {
      heading: ['If there is something', 'to build together, let me know'],
      lead: 'I usually reply within a day.',
      copyright: '© 2026. Yu Jihyeok',
    },
  };

  const ja: PersonLocale = {
    name: 'ユ・ジヒョク',
    seo: {
      title: 'ユ・ジヒョク | フルスタック開発者ポートフォリオ',
      description: `経験${seoYears}年以上のフルスタック開発者ユ・ジヒョクのポートフォリオ。KafkaとWebSocketによるリアルタイムデータ基盤の開発・運用、AI活用開発、自ら企画してリリースしたサービスを紹介します。`,
    },
    hero: {
      headline: ['画面からサーバーまで、', '一人でも{最後まで}作ります。'],
      subtitle: `${years}年間、製造・Webサービス・業務自動化の分野でシステムを設計から運用まで担い、AIをパートナーにアイデアを実際にリリースされる製品にしてきました。`,
      stats: [
        { value: `${years}年+`, label: '実務経験' },
        { value: '7件', label: '自ら企画・開発したサービス' },
        { value: 'AI Native', label: 'フルスタック' },
      ],
    },
    work: {
      eyebrow: 'Selected Work',
      heading: ['作ったものと、', 'それで変わった経験'],
      items: [
        {
          period: '2025 — 現在',
          title: '製造ビッグデータプラットフォーム (BDP-SCM)',
          body: '設備・工程・生産・品質・アラームをリアルタイムで統合管理する製造ビッグデータプラットフォームを、フルスタックで開発・運用しました。照会クエリを改善し、リアルタイムデータ送信(SSE)で1秒単位の状態更新を実装しました。',
          stats: [
            { value: '3〜5秒 → 0.2秒', label: '主要照会の応答' },
            { value: '20〜30秒 → 2.4秒', label: '履歴照会' },
          ],
        },
        {
          period: '2026',
          title: 'MESインターフェース · データマート',
          body: '社内業務として、MESインターフェース(受信データの送信ロジックとモニタリング画面)とデータマートのメタ情報照会システムを新規開発しました。DockerとJenkinsのデプロイ環境で、Spring BootとNext.jsによりサーバーと画面を一緒に実装しました。',
          stats: [
            { value: '2件', label: '新規開発' },
            { value: 'Docker · Jenkins', label: 'デプロイ環境' },
          ],
        },
        {
          period: '2026 — 現在',
          title: 'Danjinote · 不動産情報アプリ',
          body: '企画から配布まで一人で行い、iOS・Android・Webアプリとして開発・リリース・運用しています。AIをオーケストレーションして、開発速度と品質を同時に高めました。',
          stats: [
            { value: 'iOS · Android', label: '正式リリース' },
            { value: '単独', label: '企画〜運用' },
          ],
        },
        {
          period: '個人プロジェクト',
          title: 'PreopenKR · 金融データパイプライン',
          body: 'フランクフルト上場の韓国GDRの夜間乖離率を追跡します。6種の品質ゲートで異常を検知し、2年間のバックテストでシグナルを数値で検証するデータパイプラインを作りました。',
          stats: [
            { value: '0.70', label: 'バックテスト相関' },
            { value: '6種', label: 'データ品質ゲート' },
          ],
        },
        {
          period: '個人プロジェクト',
          title: 'RoomDeck · 宿泊無人管制プラットフォーム',
          body: '管制・オーナー・管理者・宿泊客のアプリとエッジゲートウェイをpnpmモノレポで構成しました。NestJSのREST・WebSocket・MQTTブローカーアダプターでリアルタイム管制イベントを処理し、k6で負荷を検証しました。Docker ComposeでDB・キャッシュ・MQTT・ストレージのインフラを構成しました。',
          stats: [
            { value: '4アプリ + GW', label: 'pnpmモノレポ' },
            { value: 'k6', label: '負荷テスト' },
          ],
        },
        {
          period: '個人プロジェクト',
          title: 'kakaoClaude · カカオトーク Claudeチャットボット',
          body: 'カカオトークのオープンチャットの部屋ごとに会話コンテキストを分離・維持するClaudeチャットボットのバックエンドです。Anthropic SDKでプロンプトと応答を処理し、Expressセッションでマルチルームの状態を管理しました。',
          stats: [
            { value: 'Claude', label: 'Anthropic SDK' },
            { value: '部屋ごと', label: 'コンテキスト維持' },
          ],
        },
        {
          period: '個人プロジェクト',
          title: 'InsightForge · マルチLLMオーケストレーション',
          body: 'ClaudeとOpenAIを目的に合わせて選択・組み合わせるLLMオーケストレーションアプリです。プロンプト管理・応答ランキング・トークンコスト追跡・モデルディベートのモジュールを自ら設計しました。',
          stats: [
            { value: 'Claude+OpenAI', label: 'マルチプロバイダー' },
            { value: 'コスト・ランキング', label: 'LLMオーケストレーション' },
          ],
        },
        {
          period: '個人プロジェクト',
          title: 'TripVoice · 旅行会話・到着通知アプリ',
          body: '旅行会話・日程・位置情報ベースの到着通知を一つにまとめたクロスプラットフォームアプリを、企画・実装・配布しました。AIで会話コンテンツと多言語処理を素早く構成しました。',
          stats: [
            { value: 'iOS · Android · Web', label: 'Capacitor' },
            { value: 'リアルタイム', label: '位置到着通知' },
          ],
        },
        {
          period: '2023 — 2024',
          title: 'JobKorea · 採用プラットフォーム運用',
          body: '大規模トラフィックの採用プラットフォームのWebサービスを運用し、AI推薦アルゴリズムの改善に参加しました。API構造の整備とクエリ(LINQ・Dapper)の改善で性能を高めました。オンプレミスサーバーとVDI・ロードバランサー環境で、Jennifer(APM)によりリアルタイムのエラーログを分析しました。',
          stats: [
            { value: '大規模', label: 'トラフィック運用' },
            { value: '性能', label: 'クエリ改善' },
          ],
        },
        {
          period: '2021 — 2022',
          title: 'Smart36 OTP · 設置作業員アプリ',
          body: 'Google OTPとWindowsロック画面に連動する認証管理Webと、Coupangの設置作業員アプリを新規開発しました。ASP.NET・React Native・AndroidでWeb・API・モバイルを一緒に実装しました。',
          stats: [
            { value: 'OTP', label: 'セキュリティ認証' },
            { value: 'Web · API · アプリ', label: 'AOS · iOS' },
          ],
        },
        {
          period: '2019 — 2020',
          title: '気候・大気意思決定支援システム',
          body: '国立環境科学院の気候・大気研究データを活用した意思決定支援システムを新規開発しました。データ管理DBの設計と可視化、複数機関の要件分析を担当しました。',
          stats: [
            { value: '研究DB', label: '設計' },
            { value: '可視化', label: '意思決定支援' },
          ],
        },
        {
          period: '2010 — 2019',
          title: 'RPA業務自動化 · 広告CRM',
          body: '広告・営業運営の反復業務を自動化するRPAデスクトップアプリを、約9年間自ら開発・運用しました。データ収集・加工パイプラインを構築し、チームを率いました。',
          stats: [
            { value: '約9年', label: 'RPA開発・運用' },
            { value: 'パイプライン', label: 'データ収集・加工' },
          ],
        },
      ],
    },
    about: {
      eyebrow: 'About',
      heading: ['6か月後の同僚が', '読むことを前提に書きます'],
      lead: '一人で速く進むより、チームが回し続けられるコードを残す方を選びます。',
      strengths: [
        { title: '境界を越えて原因まで', body: '画面に見える症状の原因が、クエリやインフラにあることも多いです。レイヤーを問わず最後まで追いかけて解決します。' },
        { title: 'AIをパートナーに', body: 'ClaudeとCursorを単なる自動補完ではなく、設計・検証のパートナーとしてオーケストレーションします。任せる部分とコードが責任を持つ部分を分けます。' },
        { title: '運用まで責任を持つ', body: 'デプロイして終わりにしません。異常検知・モニタリング・整合性の突合まで作り、明け方に起こされないシステムを目指します。' },
      ],
      stackGroups: [{}, {}, { label: 'Data · リアルタイム' }, { label: 'AI · Infra' }, { label: 'Ops · コラボレーション' }],
    },
    career: {
      eyebrow: 'Career',
      heading: ['歩んできた場所'],
      items: [
        { period: '2025.07 — 現在', org: 'Iwoo Corporation · LeadPeople', body: 'TCC Steelの製造ビッグデータプラットフォーム(BDP-SCM)をフルスタックで開発・運用しました。照会性能の改善、リアルタイムデータ送信(SSE)、バッチスケジューラ、SAP連携を担当し、MESインターフェースとデータマートも新規開発しました。' },
        { period: '2020 — 2025', org: 'Smart 36 · MIAH · Telethinkなど', body: 'Smart36のOTP・設置作業員アプリを新規開発し、JobKoreaなど大規模Webサービスを運用しながら、API構造の整備とクエリ改善で性能を高めました。' },
        { period: '2016 — 2020', org: 'Public Ad · Green Ecoなど', role: 'アプリ開発 · チームリード', body: '広告プラットフォームのCRM・RPAと環境部の課題を、チームを率いて開発しました。反復業務の自動化とデータ収集・加工パイプラインを構築しました。' },
        { period: '2010 — 2016', org: 'Ad In Store · Hwadam Media', role: 'アプリ・Web開発 · チームリード', body: 'C#でRPAと広告主管理CRMを新規開発し、開発キャリアを始めました。組織の業務フローをコードで改善しました。' },
      ],
    },
    contact: {
      heading: ['一緒に作りたいものが', 'あれば、お気軽にご連絡ください'],
      lead: '通常、1日以内にお返事します。',
      copyright: '© 2026. ユ・ジヒョク',
    },
  };

  return { en, ja };
}
