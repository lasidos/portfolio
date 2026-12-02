"""이력서 PDF(영어·일본어) HTML 생성. 실행: python3 scripts/docs/resume.py <out_dir> [marker]

한국어 원본(public/이력서_20261113.pdf)의 사실만 옮긴다. 만 나이는 넣지 않는다(자동 갱신 대상이 아님).
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import dump_meta, slot  # noqa: E402

CSS = """
@page { size: A4; margin: 14mm 15mm; }
* { box-sizing: border-box; }
body { font-family: "Apple SD Gothic Neo","Hiragino Sans","Noto Sans KR",sans-serif; color:#222; font-size:10px; line-height:1.55; margin:0; }
h1 { font-size:17px; margin:0 0 10px; font-weight:600; }
.box { border:1px solid #dcdfe3; border-radius:4px; padding:10px 14px; margin-bottom:12px; }
.name { font-size:15px; font-weight:700; }
.name small { font-weight:400; color:#777; font-size:10px; margin-left:4px; }
.kv { color:#555; margin-top:3px; }
.kv b { color:#222; margin-right:4px; font-weight:600; }
.chips span { display:inline-block; border:1px solid #cfd6df; background:#f5f7fa; border-radius:11px; padding:1px 9px; margin:2px 3px 0 0; font-size:9px; }
h2 { font-size:12.5px; margin:14px 0 6px; padding-bottom:3px; border-bottom:1px solid #222; }
.item { display:flex; gap:12px; padding:7px 0; border-bottom:1px solid #eceef1; break-inside:avoid; }
.per { width:104px; flex:none; color:#555; }
.per small { display:block; color:#888; }
.co { font-weight:700; font-size:11px; }
.co small { font-weight:400; color:#777; margin-left:5px; }
.kvl { margin-top:3px; color:#444; }
.kvl b { color:#222; }
ul { margin:4px 0 0; padding-left:14px; }
li { margin:1px 0; }
p { margin:3px 0; }
.sec { break-inside:avoid; }
.links span { display:inline-block; margin-right:12px; color:#1a56db; }
.cond div { margin:2px 0; }
.cond b { display:inline-block; width:90px; color:#555; font-weight:600; }
.pb { break-before:page; }
"""

EN = dict(
    lang="en",
    headline=lambda y: f"Full-stack developer with {y} years of experience — developing and operating a real-time manufacturing data platform",
    name="Yu Jihyeok", sex="Male", phone="Phone", email="Email", addr="Address", addrv="Bulo-dong, Seo-gu, Incheon",
    total="Total career", present="Present",
    skills="JAVA Python React JavaScript Android Kafka Jenkins Cursor MSA Full-stack MCP Swift C# ASP.NET Spring Boot Next.js MSSQL MariaDB Node.js SQL".split(" "),
    h_edu="Education", edu=[("2001.03 ~ 2006.03", "Daejin University, Composition", "Left without degree"),
                            ("1997.03 ~ 2000.02", "Hongik University Affiliated High School", "Graduated")],
    h_career="Career", dur_label="Total",
    role="Role", client="Client", env="Environment", own="In-house", dutyl="Responsibilities", job="Main duty: Web developer", job_app="Main duty: App developer",
    jobs=[
        dict(per="2026.01 ~ Present", co="Iwoo Corporation", t="Freelance", duty="TCC Steel BDP-SCM enhancement", cl="TCC Steel", rl="Full-stack development",
             env="Next.js, Spring Boot, MyBatis, JPA, MariaDB, WebSocket, Kafka, SAP JCo, GCP",
             li=["Cut core query response from 3–5 s to 0.2 s by improving the core lookup logic", "Cut history query response from 20–30 s to 2.4 s by improving the query",
                 "Developed server-sent events (SSE) for 1-second status updates", "Eased DB connection contention and raised the connection pool from 10 to 30",
                 "Developed the real-time data visualization UI", "Built the batch scheduler and SAP integration"], w=True),
        dict(per="2025.07 ~ 2025.12\n6 months", co="LeadPeople", t="Freelance", duty="TCC Steel BDP-SCM initial build", cl="TCC Steel", rl="Full-stack development",
             env="Next.js, Spring Boot, MyBatis, MariaDB, WebSocket, Kafka, SAP JCo",
             li=["Developed admin, master data and permission management", "Developed a shared Excel upload/download module", "Developed the real-time status UI", "Developed SAP integration"], w=True),
        dict(per="2025.02 ~ 2025.06\n5 months", co="Iyu System", t="Freelance team member", duty="ASE Korea document and quality management CRM website renewal", cl="ASE Korea", rl="Full-stack development",
             env="jQuery, JSP, MyBatis, Hibernate, Oracle",
             li=["Improved document and quality management processes", "Rebuilt the JSP website", "Improved performance and stability through Oracle query improvement"], w=True),
        dict(per="2025.01 ~ 2025.02\n2 months", co="Kespri", t="Freelance team member", duty="Chunjae Textbook CRM maintenance and performance optimization", cl="Chunjae Textbook", rl="Front-end and back-end development",
             env="jQuery, C#, ASP.NET, Entity Framework, MSSQL", li=["UI enhancement", "Feature improvements, analysis of recurring issues and structural improvement"], w=True),
        dict(per="2023.01 ~ 2024.12\n2 years", co="MIAH", t="Freelance team member", duty="JobKorea recruiting platform maintenance and development", cl="JobKorea", rl="Full-stack development",
             env="jQuery, C#, ASP.NET, LINQ, Dapper, MSSQL",
             li=["Web UI maintenance and development", "Took part in improving the AI recommendation algorithm, contributing to better recommendation accuracy and speed", "Improved queries and restructured the API"], w=True),
        dict(per="2021.07 ~ 2022.12\n1 year 6 months", co="Smart 36", t="Freelance team member", duty="Smart36 OTP and Coupang installer app — new development and maintenance", cl="Coupang", rl="Front-end and back-end development",
             env="React Native, Android, jQuery, C#, ASP.NET, Java, MSSQL",
             li=["Developed the mobile app (AOS/iOS)", "Developed the authentication management web and API linked to Google OTP and the Windows lock screen"], w=True),
        dict(per="2021.01 ~ 2021.06\n6 months", co="Dangam Soft", t="Freelance team member", duty="Smart36 Coupang installer app — new development", cl="Coupang", rl="Front-end and back-end development",
             env="React Native, Android, C#, ASP.NET, Java, MSSQL", li=["Developed the mobile app (AOS/iOS)", "Developed the web back office and API"], w=True),
        dict(per="2020.09 ~ 2021.01\n5 months", co="Telethink", t="Freelance team lead (media platform)", duty="KT CRM maintenance and performance optimization", cl="KT", rl="Full-stack development, team lead",
             env="jQuery, C#, ASP.NET, MyBatis, MSSQL",
             li=["Web UI maintenance and development", "Improved query performance on large DB lookups", "Wrote and delivered large data extraction queries requested by the planning team", "Feature improvements and operational stabilization"], w=True),
        dict(per="2019.11 ~ 2020.09\n11 months", co="Green Eco", t="Freelance team lead (environment planning)", duty="National Institute of Environmental Research climate and air-quality decision support system — new development", cl="Ministry of Environment", rl="App development, DB design, team lead",
             env="Android, Java, C#, MSSQL",
             li=["Requirements analysis across multiple collaborating institutions", "Designed the research data DB", "Developed the desktop app", "Developed the mobile app (AOS)", "Developed the data visualization UI"], w=False),
        dict(per="2016.01 ~ 2019.09\n3 years 9 months", co="Public Ad", t="Freelance team lead (advertising platform)", duty="Public Ad CRM·RPA — new development", cl="In-house", rl="App development, team lead",
             env="Android, C#, Java, PHP, MSSQL, MySQL",
             li=["Developed RPA desktop apps and mobile apps (AOS) for business automation", "Automated repetitive work and built data collection and processing pipelines", "Automated advertising operation processes"], w=False),
        dict(per="2015.01 ~ 2016.01\n1 year 1 month", co="Hwadam Media", t="Freelance team lead", duty="RPA business automation — new development", cl="In-house", rl="App development, team lead",
             env="C#, Node.js, MSSQL", li=["Developed RPA desktop apps for business automation", "Automated data collection and processing"], w=False),
        dict(per="2010.09 ~ 2015.01\n4 years 5 months", co="Ad In Store", t="Freelance team lead", duty="RPA and advertiser-management CRM — new development", cl="In-house", rl="App and web development, team lead",
             env="C#, ASP.NET, Node.js, MSSQL", li=["Developed RPA desktop apps for business automation", "Developed web applications", "Automated advertising operation processes"], w=False),
    ],
    h_cert="Certifications", certs=[("2024.06", "SQL Developer (SQLD)", "Korea Data Agency"), ("2002.01", "Class 1 Ordinary Driver's License", "Korean National Police Agency")],
    h_intro="Self-introduction", h_sum="Career summary",
    sum=lambda y: [
        f"{y} years as a full-stack developer, team lead, designing business systems through to operation",
        "Real-time manufacturing data platform development and operation (2025–present): full-stack development of TCC Steel BDP-SCM, real-time data delivery (SSE), batch scheduler, SAP integration",
        "Web service development and maintenance (2020–2025): KT CRM, JobKorea (took part in AI recommendation algorithm improvement), ASE Korea, Chunjae Textbook, Smart36 apps",
        "RPA·CRM for about 9 years (2010–2019, team lead): developed RPA desktop apps for business automation and built data collection and processing pipelines",
        "Key results: TCC Steel core query response cut from 3–5 s to 0.2 s, history query from 20–30 s to 2.4 s",
        "Core skills: C#, ASP.NET, Java, Spring Boot, Next.js, React Native, Android, Node.js, MariaDB, MSSQL, Oracle, Kafka, WebSocket",
        "AI-assisted development: design review, refactoring and test completion with Claude Code and Cursor; planned and built 7 personal services",
    ],
    h_who="A person who creates results through development",
    who=lambda y: [
        (True, f"I am a full-stack developer with {y} years of experience. Running an advertising agency, I experienced firsthand the inefficiencies at the points where marketing, sales, operations and settlement connect, and chose development as the way to reduce them, building business systems from design through operation."),
        (False, "On the manufacturing real-time data platform (TCC Steel BDP-SCM) I took on full-stack development and solved a problem where querying about 8 million scheduler run records took 20–30 seconds. By replacing an aggregate-style query with direct per-key lookups and merging a lookup repeated 6 times per tenant into one, I cut it to 2.4 seconds. For equipment status lookups, replacing stored-procedure calls with direct queries cut 3–5 seconds to 0.2 seconds."),
        (False, "Before that I developed and maintained web services such as KT CRM and JobKorea (2020–2025), and for about 9 years before that (2010–2019) I developed RPA desktop apps for business automation myself and led the team as both CEO and developer."),
        (False, "I use Cursor and Claude Code in parallel for design review, test completion and automation of repetitive work, and with this experience I will contribute to raising the performance of running systems and scaling them reliably."),
    ],
    h_ach="Key achievements",
    ach=[("TCC Steel BDP-SCM (manufacturing real-time data platform)", [
        "Cut core query response from 3–5 s to 0.2 s (replaced stored-procedure calls with direct queries)",
        "Cut scheduler history lookup (about 8 million records) from 20–30 s to 2.4 s (per-key direct lookup, merged repeated lookups from 6 to 1)",
        "Developed server-sent events (SSE) for 1-second status updates", "Eased DB connection contention and raised the connection pool from 10 to 30"]),
        ("Web service development and maintenance", [
            "JobKorea: took part in AI recommendation algorithm improvement, contributing to better recommendation accuracy and speed",
            "KT CRM: improved query performance on large DB lookups", "ASE Korea: improved performance and stability through Oracle query improvement"])],
    h_pp="Personal projects", pp_title="7 services I planned and developed myself",
    pp=["Using AI such as Claude Code and Cursor as design and verification partners, I handle everything from planning to development myself",
        "Danjinote: real-estate information service, officially released and operating on both iOS and Android stores (React, Node.js, automatic error monitoring)",
        "PhraseMate: English writing study app (phrasemate.co.kr), developed and operated alone as web, Android and iOS apps, with social login, push notifications and Claude API answer grading",
        "TripVoice: overseas-travel phrases and arrival-alert app, iOS/Android + Web SPA on Capacitor",
        "4 others: RoomDeck (unmanned lodging control platform), kakaoClaude (KakaoTalk Claude chatbot), PreopenKR (financial time-series data pipeline), InsightForge (multi-LLM orchestration app)"],
    h_pf="Portfolio", pf=["Portfolio PDF", "Skill inventory PDF", "Career details PDF", "https://phrasemate.co.kr", "https://danjinote.co.kr/", "https://tripvoice.co.kr/", "https://lasidos.github.io/portfolio/"],
    h_cond="Desired conditions",
    cond=[("Employment type", "Full-time, contract, freelance"), ("Location", "All of Seoul"), ("Salary", "To be decided after interview"),
          ("Position", "Back-end developer > SI development, Front-end developer"), ("Fields", "Web developer, App developer")],
    confirm="I confirm that all of the above is true.", by="Written by: Yu Jihyeok",
)
EN["pf"] = ["https://phrasemate.co.kr", "https://danjinote.co.kr/", "https://tripvoice.co.kr/", "https://lasidos.github.io/portfolio/"]

JA = dict(
    lang="ja",
    headline=lambda y: f"{y}年目のフルスタック開発者、製造リアルタイムデータプラットフォームの開発・運用経験",
    name="ユ・ジヒョク", sex="男", phone="電話", email="メール", addr="住所", addrv="Bulo-dong, Seo-gu, Incheon",
    total="総経歴", present="現在",
    skills=EN["skills"][:],
    h_edu="学歴", edu=[("2001.03 ~ 2006.03", "Daejin University 作曲科", "中退"), ("1997.03 ~ 2000.02", "弘益大学校師範大学附属高等学校", "卒業")],
    h_career="職歴", dur_label="合計",
    role="役割", client="顧客", env="開発環境", own="自社", dutyl="担当業務", job="", job_app="",
    jobs=[
        dict(per="2026.01 ~ 在職中", co="Iwoo Corporation", t="フリーランス", duty="TCC Steel BDP-SCM 高度化", cl="TCC Steel", rl="フルスタック開発",
             env="Next.js, Spring Boot, MyBatis, JPA, MariaDB, WebSocket, Kafka, SAP JCo, GCP",
             li=["主要照会ロジックの改善で応答を3〜5秒から0.2秒へ短縮", "履歴照会クエリの改善で応答を20〜30秒から2.4秒へ短縮", "リアルタイムデータ送信(SSE)の開発で1秒単位の状態更新を実現",
                 "DB接続の競合を緩和し、コネクションプールを10から30に拡大", "リアルタイムデータ可視化UIの開発", "バッチスケジューラの構築、SAP連携"], w=True),
        dict(per="2025.07 ~ 2025.12\n6か月", co="LeadPeople", t="フリーランス", duty="TCC Steel BDP-SCM 新規構築", cl="TCC Steel", rl="フルスタック開発",
             env="Next.js, Spring Boot, MyBatis, MariaDB, WebSocket, Kafka, SAP JCo",
             li=["管理者・マスターデータ・権限管理の開発", "Excelアップロード/ダウンロード共通モジュールの開発", "リアルタイム状況UIの開発", "SAP連携の開発"], w=True),
        dict(per="2025.02 ~ 2025.06\n5か月", co="Iyu System", t="フリーランス チームメンバー", duty="ASE Korea 文書・品質管理CRM ウェブサイトリニューアル", cl="ASE Korea", rl="フルスタック開発",
             env="jQuery, JSP, MyBatis, Hibernate, Oracle", li=["文書・品質管理プロセスの改善", "JSPウェブサイトの再開発", "Oracleクエリ改善による性能・安定性の向上"], w=True),
        dict(per="2025.01 ~ 2025.02\n2か月", co="Kespri", t="フリーランス チームメンバー", duty="Chunjae Textbook CRM 保守・性能最適化", cl="Chunjae Textbook", rl="フロント・バックエンド開発",
             env="jQuery, C#, ASP.NET, Entity Framework, MSSQL", li=["UI高度化", "機能改善、反復課題の分析・構造改善"], w=True),
        dict(per="2023.01 ~ 2024.12\n2年", co="MIAH", t="フリーランス チームメンバー", duty="JobKorea 採用プラットフォーム 保守・開発", cl="JobKorea", rl="フルスタック開発",
             env="jQuery, C#, ASP.NET, LINQ, Dapper, MSSQL", li=["Web UIの保守・開発", "AI推薦アルゴリズム改善に参加し、推薦精度・速度の向上に寄与", "クエリ改善、API構造の整備"], w=True),
        dict(per="2021.07 ~ 2022.12\n1年6か月", co="Smart 36", t="フリーランス チームメンバー", duty="Smart36 OTP・Coupang設置作業員アプリ 新規開発・保守", cl="Coupang", rl="フロント・バックエンド開発",
             env="React Native, Android, jQuery, C#, ASP.NET, Java, MSSQL", li=["モバイルアプリ(AOS/iOS)の開発", "Google OTP・Windowsロック画面連携の認証管理Web、APIの開発"], w=True),
        dict(per="2021.01 ~ 2021.06\n6か月", co="Dangam Soft", t="フリーランス チームメンバー", duty="Smart36 Coupang設置作業員アプリ 新規開発", cl="Coupang", rl="フロント・バックエンド開発",
             env="React Native, Android, C#, ASP.NET, Java, MSSQL", li=["モバイルアプリ(AOS/iOS)の開発", "Webバックオフィス・APIの開発"], w=True),
        dict(per="2020.09 ~ 2021.01\n5か月", co="Telethink", t="フリーランス チームリーダー(メディアプラットフォーム)", duty="KT CRM 保守・性能最適化", cl="KT", rl="フルスタック開発、チームリード",
             env="jQuery, C#, ASP.NET, MyBatis, MSSQL",
             li=["Web UIの保守・開発", "大容量DB照会クエリの改善による照会性能の向上", "企画チーム依頼の大容量データ抽出クエリの作成・提供", "機能改善、運用安定化"], w=True),
        dict(per="2019.11 ~ 2020.09\n11か月", co="Green Eco", t="フリーランス チームリーダー(環境計画部)", duty="国立環境科学院 気候・大気意思決定支援システム 新規開発", cl="環境部", rl="アプリ開発、DB設計、チームリード",
             env="Android, Java, C#, MSSQL", li=["複数機関協業の要件分析", "研究データDBの設計", "デスクトップアプリの開発", "モバイルアプリ(AOS)の開発", "データ可視化UIの開発"], w=False),
        dict(per="2016.01 ~ 2019.09\n3年9か月", co="Public Ad", t="フリーランス チームリーダー(広告プラットフォーム)", duty="Public Ad CRM·RPA 新規開発", cl="自社", rl="アプリ開発、チームリード",
             env="Android, C#, Java, PHP, MSSQL, MySQL", li=["業務自動化デスクトップアプリ(RPA)・モバイルアプリ(AOS)の開発", "反復業務の自動化、データ収集・加工パイプラインの構築", "広告運営プロセスの自動化"], w=False),
        dict(per="2015.01 ~ 2016.01\n1年1か月", co="Hwadam Media", t="フリーランス チームリーダー", duty="RPA業務自動化 新規開発", cl="自社", rl="アプリ開発、チームリード",
             env="C#, Node.js, MSSQL", li=["業務自動化デスクトップアプリ(RPA)の開発", "データ収集・処理の自動化"], w=False),
        dict(per="2010.09 ~ 2015.01\n4年5か月", co="Ad In Store", t="フリーランス チームリーダー", duty="RPA・広告主管理CRM 新規開発", cl="自社", rl="アプリ・Web開発、チームリード",
             env="C#, ASP.NET, Node.js, MSSQL", li=["業務自動化デスクトップアプリ(RPA)の開発", "Webアプリケーションの開発", "広告運営プロセスの自動化"], w=False),
    ],
    h_cert="資格", certs=[("2024.06", "SQL開発者 (SQLD)", "韓国データ産業振興院"), ("2002.01", "普通第一種運転免許", "警察庁")],
    h_intro="自己紹介書", h_sum="経歴要約",
    sum=lambda y: [
        f"{y}年目のフルスタック開発者、チームリード、業務システムの設計から運用まで",
        "製造リアルタイムデータプラットフォームの開発・運用(2025〜現在): TCC Steel BDP-SCMのフルスタック開発、リアルタイムデータ送信(SSE)、バッチスケジューラ、SAP連携",
        "Webサービスの開発・保守(2020〜2025): KT CRM、JobKorea(AI推薦アルゴリズム改善に参加)、ASE Korea、Chunjae Textbook、Smart36アプリ",
        "RPA·CRM 約9年(2010〜2019、チームリード): 業務自動化デスクトップアプリ(RPA)の開発、データ収集・加工パイプラインの構築",
        "代表的な成果: TCC Steelの主要照会応答を3〜5秒から0.2秒へ、履歴照会を20〜30秒から2.4秒へ短縮",
        "主要技術: C#, ASP.NET, Java, Spring Boot, Next.js, React Native, Android, Node.js, MariaDB, MSSQL, Oracle, Kafka, WebSocket",
        "AI活用開発: Claude Code·Cursorを活用した設計検証・リファクタリング・テスト補完、個人サービス7件を企画・開発",
    ],
    h_who="開発で成果を出す人",
    who=lambda y: [
        (True, f"{y}年目のフルスタック開発者です。広告代理店を運営する中で、マーケティング・営業・運営・精算がつながる部分の非効率を自ら経験し、それを減らす方法として開発を選び、業務システムを設計から運用まで作ってきました。"),
        (False, "製造リアルタイムデータプラットフォーム(TCC Steel BDP-SCM)でフルスタック開発を担い、約800万件のスケジューラ実行履歴を照会するのに20〜30秒かかる問題を解決しました。集計方式のクエリをキー別の直接照会に変え、テナントごとに6回繰り返していた照会を1回にまとめて2.4秒に短縮しました。設備状態の照会は、プロシージャ呼び出しを直接クエリに変えて3〜5秒から0.2秒に短縮しました。"),
        (False, "それ以前はKT CRM、JobKoreaなどのWebサービスを開発・保守し(2020〜2025)、その前の約9年(2010〜2019)は業務自動化デスクトップアプリ(RPA)を自ら開発し、代表兼開発者としてチームを率いました。"),
        (False, "CursorとClaude Codeで設計検証とテスト補完、反復作業の自動化を並行しており、この経験を活かして運用中のシステムの性能を高め、安定的に拡張することに貢献します。"),
    ],
    h_ach="主な業務成果",
    ach=[("TCC Steel BDP-SCM (製造リアルタイムデータプラットフォーム)", [
        "主要照会の応答を3〜5秒から0.2秒へ短縮(プロシージャ呼び出しを直接クエリに転換)",
        "スケジューラ履歴照会(約800万件)を20〜30秒から2.4秒へ短縮(キー別直接照会、反復照会を6回から1回に統合)",
        "リアルタイムデータ送信(SSE)の開発で1秒単位の状態更新を実現", "DB接続の競合を緩和し、コネクションプールを10から30に拡大"]),
        ("Webサービスの開発・保守", [
            "JobKorea: AI推薦アルゴリズム改善に参加し、推薦精度・速度の向上に寄与", "KT CRM: 大容量DB照会クエリの改善による照会性能の向上", "ASE Korea: Oracleクエリ改善による性能・安定性の向上"])],
    h_pp="個人プロジェクト", pp_title="自ら企画・開発したサービス7件",
    pp=["Claude Code·CursorなどのAIを設計・検証パートナーとして活用し、企画から開発まで自ら行う",
        "Danjinote: 不動産情報サービス、iOS·Android両ストアで正式リリース・運用(React, Node.js, 自動エラーモニタリング)",
        "PhraseMate: 英作文学習アプリ(phrasemate.co.kr)、Web·Android·iOSアプリとして単独開発・運用、ソーシャルログイン·プッシュ通知·Claude APIによる解答判定",
        "TripVoice: 海外旅行の会話·到着通知アプリ、CapacitorベースのiOS·Android + Web SPA",
        "その他4件: RoomDeck(宿泊無人管制プラットフォーム)、kakaoClaude(カカオトーク Claudeチャットボット)、PreopenKR(金融時系列データパイプライン)、InsightForge(マルチLLMオーケストレーションアプリ)"],
    h_pf="ポートフォリオ", pf=["https://phrasemate.co.kr", "https://danjinote.co.kr/", "https://tripvoice.co.kr/", "https://lasidos.github.io/portfolio/"],
    h_cond="希望勤務条件",
    cond=[("雇用形態", "正社員、契約社員、フリーランス"), ("希望勤務地", "ソウル全域"), ("希望年俸", "面接後に決定"),
          ("職種", "バックエンド開発者 > SI開発、フロントエンド開発者"), ("応募分野", "Web開発者、アプリ開発者")],
    confirm="上記の記載事項はすべて事実と相違ないことを確認します。", by="作成者: ユ・ジヒョク",
)


def e(x):
    return html.escape(x).replace("\n", "<br>")


def build_full(d, marker):
    count = [0]

    def S(w, kind, fs):
        i = count[0]
        count[0] += 1
        return slot(f"DUR{i}", w, kind, marker, fs)

    ja = d["lang"] == "ja"
    # 헤드라인·요약·자기소개의 "N년" 숫자 자리는 좁은 slot, 총 경력은 넓은 slot
    head_slot = S(23, "y", 17)
    if ja:
        headline = f"{head_slot}年目のフルスタック開発者、製造リアルタイムデータプラットフォームの開発・運用経験"
    else:
        headline = f"Full-stack developer with {head_slot} years of experience — developing and operating a real-time manufacturing data platform"
    ym_unit = 100
    total_top = S(ym_unit, "ym", 10)
    total_hdr = S(ym_unit, "ym", 10)
    sum_slot = S(15, "y", 10)
    who_slot = S(15, "y", 10)

    body = []
    body.append(f"<h1>{headline}</h1>")
    chips = "".join(f"<span>{e(s)}</span>" for s in d["skills"])
    body.append(
        f'<div class="box"><div class="name">{e(d["name"])}<small>{e(d["sex"])}</small></div>'
        f'<div class="kv"><b>{d["phone"]}</b>010-4523-6314 &nbsp;&nbsp; <b>{d["email"]}</b>lasidos@naver.com</div>'
        f'<div class="kv"><b>{d["addr"]}</b>{e(d["addrv"])}</div>'
        f'<div class="kv"><b>{d["total"]}</b>{total_top}</div>'
        f'<div class="chips" style="margin-top:6px">{chips}</div></div>'
    )
    body.append(f'<h2>{d["h_edu"]}</h2>' + "".join(
        f'<div class="item"><div class="per">{e(a)}</div><div><span class="co">{e(b)}</span> <small style="color:#777">{e(c)}</small></div></div>' for a, b, c in d["edu"]))
    body.append(f'<h2>{d["h_career"]} &nbsp;<small style="font-weight:400;font-size:10px">{d["dur_label"]} {total_hdr}</small></h2>')
    for j in d["jobs"]:
        li = "".join(f"<li>{e(x)}</li>" for x in j["li"])
        body.append(
            f'<div class="item"><div class="per">{e(j["per"])}</div><div style="flex:1">'
            f'<div class="co">{e(j["co"])}<small>{e(j["t"])}</small></div>'
            f'<div class="kvl"><b>{d["dutyl"]}:</b> {e(j["duty"])}</div>'
            f'<div class="kvl"><b>{d["client"]}:</b> {e(j["cl"])} &nbsp; <b>{d["role"]}:</b> {e(j["rl"])}</div>'
            f'<div class="kvl"><b>{d["env"]}:</b> {e(j["env"])}</div><ul>{li}</ul></div></div>'
        )
    body.append(f'<h2>{d["h_cert"]}</h2>' + "".join(
        f'<div class="item"><div class="per">{a}</div><div><span class="co">{e(b)}</span> <small style="color:#777">{e(c)}</small></div></div>' for a, b, c in d["certs"]))

    body.append(f'<div class="pb"></div><h2>{d["h_intro"]}</h2><div class="sec"><b>{d["h_sum"]}</b><ul>')
    sums = d["sum"](sum_slot)
    for s in sums:
        body.append(f"<li>{s if sum_slot in s else e(s)}</li>")
    body.append("</ul></div>")
    body.append(f'<div class="sec"><p style="margin-top:10px"><b>{d["h_who"]}</b></p>')
    for first, txt in d["who"](who_slot):
        body.append(f"<p>{txt if who_slot in txt else e(txt)}</p>")
    body.append("</div>")
    body.append(f'<h2>{d["h_ach"]}</h2>')
    for t, items in d["ach"]:
        body.append(f'<div class="sec"><b>{e(t)}</b><ul>' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></div>")
    body.append(f'<h2>{d["h_pp"]}</h2><div class="sec"><b>{e(d["pp_title"])}</b><ul>' + "".join(f"<li>{e(x)}</li>" for x in d["pp"]) + "</ul></div>")
    body.append(f'<h2>{d["h_pf"]}</h2><div class="links">' + "".join(f"<span>{e(x)}</span>" for x in d["pf"]) + "</div>")
    body.append(f'<h2>{d["h_cond"]}</h2><div class="cond">' + "".join(f"<div><b>{e(a)}</b>{e(b)}</div>" for a, b in d["cond"]) + "</div>")
    body.append(f'<p style="margin-top:14px;color:#555">{e(d["confirm"])}<br>{e(d["by"])}</p>')
    return f'<!doctype html><html lang="{d["lang"]}"><head><meta charset="utf-8"><title>Resume</title><style>{CSS}</style></head><body>' + "".join(body) + "</body></html>"


if __name__ == "__main__":
    out = sys.argv[1]
    marker = sys.argv[2] if len(sys.argv) > 2 else ""
    for d in (EN, JA):
        with open(f"{out}/resume_{d['lang']}.html", "w") as f:
            f.write(build_full(d, marker))
        dump_meta(f"{out}/meta_resume_{d['lang']}.json")
