"""경력기술서 PDF(영어·일본어) HTML 생성. 실행: python3 scripts/docs/career.py <out_dir> [marker]

한국어 원본(public/경력기술서_유지혁.pdf)의 사실만 옮긴다.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import dump_meta, slot  # noqa: E402

CSS = """
@page { size: A4; margin: 12mm 12mm; }
@page wide { size: A4 landscape; margin: 10mm 10mm; }
* { box-sizing: border-box; }
body { font-family: "Apple SD Gothic Neo","Hiragino Sans","Noto Sans KR",sans-serif; color:#1a1a1a; font-size:9.5px; line-height:1.45; margin:0; }
h1 { text-align:center; font-size:22px; margin:0 0 4px; letter-spacing:.04em; }
.note { color:#c0392b; font-size:8.5px; margin:0 0 6px; }
h2 { font-size:11px; margin:12px 0 4px; }
table { width:100%; border-collapse:collapse; margin-bottom:4px; table-layout:fixed; }
th, td { border:1px solid #444; padding:4px 5px; vertical-align:middle; text-align:center; word-break:break-word; }
th { background:#dbe8f3; font-weight:700; }
td.l { text-align:left; }
.wide { page: wide; break-before: page; }
.detail td, .detail th { font-size:8.2px; padding:3px 4px; }
.pb { break-before: page; }
"""

L = {
    "en": dict(
        lang="en", title="Career Details", note="*Rows may be added where more input is needed.",
        s1="1. Personal information", name="Name", nm="Yu Jihyeok", gender="Gender", g="Male",
        birth="Date of birth", field="Applying field", fld="Full-stack development (web)",
        org="Affiliation", orgv="Iwoo Corporation", grade="Skill grade", phone="Phone", career="Career", addr="Address",
        addrv="Bulo-dong, Seo-gu, Incheon",
        s2="2. Education", eh=["Period", "School", "Location", "Major", "Degree", "Status"],
        edu=[["2001.03 ~ 2006.03", "Daejin University", "Pocheon, Gyeonggi", "Composition", "University (4-year)", "Left without degree"],
             ["1997.03 ~ 2000.02", "Hongik University Affiliated High School", "Seoul", "-", "High school", "Graduated"]],
        s3="3. Career", ch=["Period", "Company", "Final title", "Responsibilities"],
        s4="4. Training", th=["Period", "Course", "Institution"],
        s5="5. Certifications", cth=["Certificate", "Grade", "Date", "Issuer"],
        certs=[["SQL Developer (SQLD)", "-", "2024.06", "Korea Data Agency"],
               ["Class 1 Ordinary Driver's License", "Class 1 Ordinary", "2002.01", "Korean National Police Agency"]],
        s6="6. Language ability", lh=["Language", "Test", "Score/grade", "Date", "Issuer"],
        s7="7. Military service", mh=["Type", "Period", "Branch", "Rank", "Exemption reason"],
        detail="Detailed project descriptions",
        dh=["Project\n(task)", "Period", "Client", "Company", "Role", "Environment"],
        dh2=["Device / OS", "Language", "DB", "Tool", "Other"],
        present="Present", own="In-house",
        career_rows=[
            ["2026.01 ~ Present", "Iwoo Corporation", "Principal Researcher", "TCC Steel BDP-SCM enhancement: cut core query response from 3–5 s to 0.2 s and history queries from 20–30 s to 2.4 s; real-time data delivery and visualization UI, batch scheduler, SAP integration"],
            ["2025.07 ~ 2025.12", "LeadPeople", "-", "TCC Steel BDP-SCM initial build: admin, master data and permission management, shared Excel upload/download module, real-time status UI, SAP integration"],
            ["2025.02 ~ 2025.06", "Iyu System", "-", "ASE Korea document and quality management CRM: JSP website rebuild, improved performance and stability through Oracle query improvement"],
            ["2025.01 ~ 2025.02", "Kespri", "-", "Chunjae Textbook CRM: UI enhancement, feature improvements, performance optimization"],
            ["2023.01 ~ 2024.12", "MIAH", "-", "JobKorea recruiting platform: web UI maintenance and development, contributed to better recommendation accuracy and speed by taking part in AI recommendation algorithm improvement, query improvement and API restructuring"],
            ["2021.07 ~ 2022.12", "Smart 36", "Principal Researcher", "Smart36 OTP and Coupang installer app: authentication management web and API, mobile app (AOS/iOS) development and maintenance"],
            ["2021.01 ~ 2021.06", "Dangam Soft", "-", "Smart36 Coupang installer app: web back office and API, new mobile app development"],
            ["2020.09 ~ 2021.01", "Telethink", "Manager / Team lead", "KT CRM: web UI development, improved query performance on large DB lookups, wrote and delivered large data extraction queries requested by the planning team, feature improvements and operational stabilization"],
            ["2019.11 ~ 2020.09", "Green Eco", "Manager / Team lead", "National Institute of Environmental Research climate and air-quality decision support system (Ministry of Environment project): multi-institution requirements analysis, research data DB design, desktop and mobile app development, data visualization UI"],
            ["2016.01 ~ 2019.09", "Public Ad", "CEO", "Public Ad CRM·RPA: developed RPA desktop apps and mobile apps for business automation, automated repetitive work, built data collection and processing pipelines, automated advertising operation processes"],
            ["2015.01 ~ 2016.01", "Hwadam Media", "Manager / Team lead", "RPA business automation: developed RPA desktop apps, automated data collection and processing"],
            ["2010.09 ~ 2015.01", "Ad In Store", "CEO", "RPA and advertiser-management CRM: developed RPA desktop apps and web applications, automated advertising operation processes"],
        ],
        projects=[
            ["TCC Steel BDP-SCM\n(enhancement)", "2026.01 ~\nPresent", "TCC Steel", "Iwoo Corporation", "Full-stack development", "Web / GCP", "Java\nTypeScript", "MariaDB", "Spring Boot, MyBatis, JPA, Next.js", "Kafka, WebSocket/SSE, SAP JCo, GCP"],
            ["TCC Steel BDP-SCM\n(initial build)", "2025.07 ~\n2025.12", "TCC Steel", "LeadPeople", "Full-stack development", "Web / GCP", "Java\nTypeScript", "MariaDB", "Spring Boot, MyBatis, JPA, Next.js", "Kafka, WebSocket, SAP JCo, GCP"],
            ["ASE Korea document & quality management CRM\n(website renewal)", "2025.02 ~\n2025.06", "ASE Korea", "Iyu System", "Full-stack development", "Web", "Java (JSP)\nJavaScript", "Oracle", "MyBatis, Hibernate, jQuery", ""],
            ["Chunjae Textbook CRM\n(maintenance and optimization)", "2025.01 ~\n2025.02", "Chunjae Textbook", "Kespri", "Front-end and back-end development", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, Entity Framework, jQuery", ""],
            ["JobKorea recruiting platform\n(maintenance and development)", "2023.01 ~\n2024.12", "JobKorea", "MIAH", "Full-stack development", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, LINQ, Dapper, jQuery", ""],
            ["Smart36 OTP · Coupang installer app\n(new development and maintenance)", "2021.07 ~\n2022.12", "Coupang", "Smart 36", "Front-end and back-end development", "Web, Android, iOS", "C#, Java\nJavaScript", "MSSQL", "ASP.NET, React Native, jQuery", "Google OTP, Windows lock-screen integration"],
            ["Smart36 Coupang installer app\n(new development)", "2021.01 ~\n2021.06", "Coupang", "Dangam Soft", "Front-end and back-end development", "Web, Android, iOS", "C#, Java\nJavaScript", "MSSQL", "ASP.NET, React Native, jQuery", ""],
            ["KT CRM\n(maintenance and optimization)", "2020.09 ~\n2021.01", "KT", "Telethink", "Full-stack development", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, MyBatis, jQuery", ""],
            ["Climate and air-quality decision support system\n(new development)", "2019.11 ~\n2020.09", "Ministry of Environment", "Green Eco", "App development, DB design", "Windows, Android", "C#\nJava", "MSSQL", "DevExpress", "API"],
            ["Public Ad CRM·RPA\n(new development)", "2016.01 ~\n2019.09", "In-house", "Public Ad", "App development, team lead", "Windows, Android", "C#, Java\nPHP", "MSSQL\nMySQL", "-", "API"],
            ["RPA application\n(new development)", "2015.01 ~\n2016.01", "In-house", "Hwadam Media", "App development, team lead", "Windows", "C#\nNode.js", "MSSQL", "-", ""],
            ["RPA · advertiser-management CRM\n(new development)", "2010.09 ~\n2015.01", "In-house", "Ad In Store", "App and web development, team lead", "Windows, Web", "C#\nNode.js", "MSSQL", "ASP.NET", ""],
            ["PhraseMate English writing study app\n(planning to operation)", "2026.11 ~\nIn progress", "Personal project (phrasemate.co.kr)", "Individual", "Full-stack development", "Web, Android, iOS", "JavaScript\nSwift, Java", "SQLite", "Node.js, Express, Vite, Capacitor, Cloudflare Tunnel", "Social login (Kakao, Naver, Apple, Google), APNs push, Claude API answer grading"],
            ["PreopenKR (GDR overnight tracking)\n(planning to development)", "2026.08 ~\n2026.11", "Personal project", "Individual", "Full-stack development", "Web", "-", "-", "Node.js, Express, Luxon, PWA", "6 data quality gates, backtest verification"],
            ["Danjinote real-estate information service\n(planning to operation)", "2026.07 ~\nIn progress", "Personal project", "Individual", "Full-stack development\n(planning to operation)", "Web, Android, iOS", "TypeScript", "-", "React, Node.js, REST API", "Global error-collection monitoring"],
            ["TripVoice travel phrases and arrival-alert app\n(planning to deployment)", "2026.06 ~\n2026.07", "Personal project (tripvoice.co.kr)", "Individual", "Full-stack development", "Web, Android, iOS", "-", "-", "Capacitor, Node.js", "Location-based arrival alerts"],
            ["RoomDeck unmanned lodging control platform\n(implemented, not deployed)", "2026.06", "Personal project", "Individual", "Full-stack development", "Web", "TypeScript", "PostgreSQL", "NestJS, Prisma, zod, Docker, k6", "MQTT, WebSocket, pnpm monorepo"],
            ["kakaoClaude KakaoTalk Claude chatbot\n(implemented, not deployed)", "2026.04", "Personal project", "Individual", "Full-stack development", "-", "-", "-", "Node.js, Express, Anthropic Claude SDK", "Session-based multi-room state management"],
        ],
        dur=("ym", "{ym}"),
    ),
    "ja": dict(
        lang="ja", title="職務経歴書", note="*追加入力が必要な場合は、行を追加できます。",
        s1="1. 個人情報", name="氏名", nm="ユ・ジヒョク", gender="性別", g="男",
        birth="生年月日", field="応募分野", fld="フルスタック開発(Web開発)",
        org="所属", orgv="Iwoo Corporation", grade="技術等級", phone="連絡先", career="経歴", addr="住所",
        addrv="Bulo-dong, Seo-gu, Incheon",
        s2="2. 学歴", eh=["在学期間", "学校名", "所在地", "学科/専攻", "学位", "卒業区分"],
        edu=[["2001.03 ~ 2006.03", "Daejin University", "京畿道 抱川", "作曲科", "大学(4年制)", "中退"],
             ["1997.03 ~ 2000.02", "弘益大学校師範大学附属高等学校", "ソウル", "-", "高等学校", "卒業"]],
        s3="3. 職歴", ch=["期間", "会社名", "最終職位", "担当業務"],
        s4="4. 研修", th=["学習期間", "課程名", "教育機関"],
        s5="5. 保有資格", cth=["資格名", "等級", "取得日", "発行元"],
        certs=[["SQL開発者 (SQLD)", "-", "2024.06", "韓国データ産業振興院"],
               ["普通第一種運転免許", "第一種普通", "2002.01", "警察庁"]],
        s6="6. 語学力", lh=["言語", "試験名", "点数/等級", "取得日", "発行元"],
        s7="7. 兵役", mh=["区分", "服務期間", "兵科", "階級", "免除理由"],
        detail="職務詳細(プロジェクト別)",
        dh=["プロジェクト名\n(業務名)", "参加期間", "顧客", "勤務会社", "役割", "開発環境"],
        dh2=["機種 / OS", "言語", "DB", "ツール", "その他"],
        present="現在", own="自社",
        career_rows=[
            ["2026.01 ~ 在職中", "Iwoo Corporation", "主任研究員", "TCC Steel BDP-SCM 高度化: 主要照会の応答を3〜5秒から0.2秒へ、履歴照会を20〜30秒から2.4秒へ短縮、リアルタイムデータ送信・可視化UI、バッチスケジューラ、SAP連携"],
            ["2025.07 ~ 2025.12", "LeadPeople", "-", "TCC Steel BDP-SCM 新規構築: 管理者・マスターデータ・権限管理の開発、Excelアップロード/ダウンロード共通モジュール、リアルタイム状況UI、SAP連携"],
            ["2025.02 ~ 2025.06", "Iyu System", "-", "ASE Korea 文書・品質管理CRM: JSPウェブサイトの再開発、Oracleクエリ改善による性能・安定性の向上"],
            ["2025.01 ~ 2025.02", "Kespri", "-", "Chunjae Textbook CRM: UI高度化、機能改善、性能最適化"],
            ["2023.01 ~ 2024.12", "MIAH", "-", "JobKorea 採用プラットフォーム: Web UIの保守・開発、AI推薦アルゴリズム改善への参加で推薦精度・速度の向上に寄与、クエリ改善・API構造の整備"],
            ["2021.07 ~ 2022.12", "Smart 36", "主任研究員", "Smart36 OTP・Coupang設置作業員アプリ: 認証管理Web・API、モバイルアプリ(AOS/iOS)の開発・保守"],
            ["2021.01 ~ 2021.06", "Dangam Soft", "-", "Smart36 Coupang設置作業員アプリ: Webバックオフィス・API、モバイルアプリの新規開発"],
            ["2020.09 ~ 2021.01", "Telethink", "課長 / チームリーダー", "KT CRM: Web UI開発、大容量DB照会クエリの改善による照会性能の向上、企画チーム依頼の大容量データ抽出クエリの作成・提供、機能改善・運用安定化"],
            ["2019.11 ~ 2020.09", "Green Eco", "課長 / チームリーダー", "国立環境科学院 気候・大気意思決定支援システム(環境部課題): 複数機関協業の要件分析、研究データDB設計、デスクトップ・モバイルアプリ開発、データ可視化UI開発"],
            ["2016.01 ~ 2019.09", "Public Ad", "代表", "Public Ad CRM·RPA: 業務自動化デスクトップアプリ(RPA)・モバイルアプリの開発、反復業務の自動化、データ収集・加工パイプラインの構築、広告運営プロセスの自動化"],
            ["2015.01 ~ 2016.01", "Hwadam Media", "課長 / チームリーダー", "RPA業務自動化: 業務自動化デスクトップアプリ(RPA)の開発、データ収集・処理の自動化"],
            ["2010.09 ~ 2015.01", "Ad In Store", "代表", "RPA・広告主管理CRM: 業務自動化デスクトップアプリ(RPA)・Webアプリケーションの開発、広告運営プロセスの自動化"],
        ],
        projects=[
            ["TCC Steel BDP-SCM\n(高度化)", "2026.01 ~\n在職中", "TCC Steel", "Iwoo Corporation", "フルスタック開発", "Web / GCP", "Java\nTypeScript", "MariaDB", "Spring Boot, MyBatis, JPA, Next.js", "Kafka, WebSocket/SSE, SAP JCo, GCP"],
            ["TCC Steel BDP-SCM\n(新規構築)", "2025.07 ~\n2025.12", "TCC Steel", "LeadPeople", "フルスタック開発", "Web / GCP", "Java\nTypeScript", "MariaDB", "Spring Boot, MyBatis, JPA, Next.js", "Kafka, WebSocket, SAP JCo, GCP"],
            ["ASE Korea 文書・品質管理CRM\n(ウェブサイトリニューアル)", "2025.02 ~\n2025.06", "ASE Korea", "Iyu System", "フルスタック開発", "Web", "Java (JSP)\nJavaScript", "Oracle", "MyBatis, Hibernate, jQuery", ""],
            ["Chunjae Textbook CRM\n(保守・性能最適化)", "2025.01 ~\n2025.02", "Chunjae Textbook", "Kespri", "フロント・バックエンド開発", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, Entity Framework, jQuery", ""],
            ["JobKorea 採用プラットフォーム\n(保守・開発)", "2023.01 ~\n2024.12", "JobKorea", "MIAH", "フルスタック開発", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, LINQ, Dapper, jQuery", ""],
            ["Smart36 OTP・Coupang設置作業員アプリ\n(新規開発・保守)", "2021.07 ~\n2022.12", "Coupang", "Smart 36", "フロント・バックエンド開発", "Web, Android, iOS", "C#, Java\nJavaScript", "MSSQL", "ASP.NET, React Native, jQuery", "Google OTP, Windowsロック画面連携"],
            ["Smart36 Coupang設置作業員アプリ\n(新規開発)", "2021.01 ~\n2021.06", "Coupang", "Dangam Soft", "フロント・バックエンド開発", "Web, Android, iOS", "C#, Java\nJavaScript", "MSSQL", "ASP.NET, React Native, jQuery", ""],
            ["KT CRM\n(保守・性能最適化)", "2020.09 ~\n2021.01", "KT", "Telethink", "フルスタック開発", "Web", "C#\nJavaScript", "MSSQL", "ASP.NET, MyBatis, jQuery", ""],
            ["気候・大気意思決定支援システム\n(新規開発)", "2019.11 ~\n2020.09", "環境部", "Green Eco", "アプリ開発、DB設計", "Windows, Android", "C#\nJava", "MSSQL", "DevExpress", "API"],
            ["Public Ad CRM·RPA\n(新規開発)", "2016.01 ~\n2019.09", "自社", "Public Ad", "アプリ開発、チームリード", "Windows, Android", "C#, Java\nPHP", "MSSQL\nMySQL", "-", "API"],
            ["RPAアプリケーション\n(新規開発)", "2015.01 ~\n2016.01", "自社", "Hwadam Media", "アプリ開発、チームリード", "Windows", "C#\nNode.js", "MSSQL", "-", ""],
            ["RPA · 広告主管理CRM\n(新規開発)", "2010.09 ~\n2015.01", "自社", "Ad In Store", "アプリ・Web開発、チームリード", "Windows, Web", "C#\nNode.js", "MSSQL", "ASP.NET", ""],
            ["PhraseMate 英作文学習アプリ\n(企画〜運用)", "2026.11 ~\n進行中", "個人プロジェクト(phrasemate.co.kr)", "個人", "フルスタック開発", "Web, Android, iOS", "JavaScript\nSwift, Java", "SQLite", "Node.js, Express, Vite, Capacitor, Cloudflare Tunnel", "ソーシャルログイン(Kakao, Naver, Apple, Google)、APNsプッシュ、Claude API解答判定"],
            ["PreopenKR (GDR夜間追跡)\n(企画〜開発)", "2026.08 ~\n2026.11", "個人プロジェクト", "個人", "フルスタック開発", "Web", "-", "-", "Node.js, Express, Luxon, PWA", "データ品質ゲート6種、バックテスト検証"],
            ["Danjinote 不動産情報サービス\n(企画〜運用)", "2026.07 ~\n進行中", "個人プロジェクト", "個人", "フルスタック開発\n(企画〜運用)", "Web, Android, iOS", "TypeScript", "-", "React, Node.js, REST API", "グローバルエラー収集モニタリング"],
            ["TripVoice 旅行会話・到着通知アプリ\n(企画〜配布)", "2026.06 ~\n2026.07", "個人プロジェクト (tripvoice.co.kr)", "個人", "フルスタック開発", "Web, Android, iOS", "-", "-", "Capacitor, Node.js", "位置情報ベースの到着通知"],
            ["RoomDeck 宿泊無人管制プラットフォーム\n(実装完了・未配布)", "2026.06", "個人プロジェクト", "個人", "フルスタック開発", "Web", "TypeScript", "PostgreSQL", "NestJS, Prisma, zod, Docker, k6", "MQTT, WebSocket, pnpmモノレポ"],
            ["kakaoClaude カカオトーク Claudeチャットボット\n(実装完了・未配布)", "2026.04", "個人プロジェクト", "個人", "フルスタック開発", "-", "-", "-", "Node.js, Express, Anthropic Claude SDK", "セッションベースのマルチルーム状態管理"],
        ],
    ),
}


# 운영환경(서버·네트워크·형상관리·배포·협업·모니터링)과 이우코퍼레이션 신규 프로젝트 2건. 고객사 이름은 표시하지 않는다.
OPS = {
    "en": ("Operations: ", {
        0: "GCP, Linux, Git, Jenkins, Trello", 1: "GCP, Linux, Git, Jenkins, Trello",
        2: "Linux, Tomcat, internal network (network separation), SVN, Slack",
        3: "Windows Server, IIS, SVN, Slack",
        4: "On-premises, Windows Server, IIS, VDI, load balancer, Git, Jenkins, Jira, Slack, Jennifer (APM), GA tagging",
        5: "Windows Server, IIS, Git, Trello, Teams", 6: "Windows Server, IIS, Git, Trello, Teams",
        7: "AWS, Windows Server, IIS, VDI, SVN, Jenkins"}),
    "ja": ("運用環境: ", {
        0: "GCP, Linux, Git, Jenkins, Trello", 1: "GCP, Linux, Git, Jenkins, Trello",
        2: "Linux, Tomcat, 内部網(ネットワーク分離), SVN, Slack",
        3: "Windows Server, IIS, SVN, Slack",
        4: "オンプレミス, Windows Server, IIS, VDI, ロードバランサー, Git, Jenkins, Jira, Slack, Jennifer(APM), GAタグ付け",
        5: "Windows Server, IIS, Git, Trello, Teams", 6: "Windows Server, IIS, Git, Trello, Teams",
        7: "AWS, Windows Server, IIS, VDI, SVN, Jenkins"}),
}
NEW = {
    "en": [
        ["MES interface\n(new development)", "2026.08 ~\n2026.11", "-", "Iwoo Corporation", "Full-stack development", "Web", "Java", "PostgreSQL", "Spring Boot, JDBC", "Interface monitoring screen, data delivery logic\nOperations: Docker, Jenkins, Git (GitLab)"],
        ["Data mart metadata lookup system\n(new development)", "2026.08 ~\n2026.09", "-", "Iwoo Corporation", "Full-stack development", "Web", "Java", "PostgreSQL", "Spring Boot, JDBC, Next.js", "Lookup API and screens for schema, attribute and SP definitions\nOperations: Docker, Jenkins, Git (GitLab)"],
    ],
    "ja": [
        ["MESインターフェース\n(新規開発)", "2026.08 ~\n2026.11", "-", "Iwoo Corporation", "フルスタック開発", "Web", "Java", "PostgreSQL", "Spring Boot, JDBC", "インターフェースモニタリング画面、データ送信ロジック\n運用環境: Docker, Jenkins, Git(GitLab)"],
        ["データマート メタ情報照会システム\n(新規開発)", "2026.08 ~\n2026.09", "-", "Iwoo Corporation", "フルスタック開発", "Web", "Java", "PostgreSQL", "Spring Boot, JDBC, Next.js", "スキーマ・属性・SP定義の照会APIと画面\n運用環境: Docker, Jenkins, Git(GitLab)"],
    ],
}
ROOMDECK = {"en": "Docker Compose infrastructure (DB, cache, MQTT, storage)", "ja": "Docker Composeによるインフラ構成(DB・キャッシュ・MQTT・ストレージ)"}
CAREER_ADD = {"en": "; new development of an MES interface and a data mart", "ja": "; MESインターフェース・データマートの新規開発"}
for _k, (_label, _ops) in OPS.items():
    _d = L[_k]
    for _i, _t in _ops.items():
        _r = _d["projects"][_i]
        _r[9] = (_r[9] + "\n" if _r[9] else "") + _label + _t
    for _r in _d["projects"]:
        if _r[0].startswith("RoomDeck"):
            _r[9] = _r[9] + "\n" + ROOMDECK[_k]
    _d["projects"][1:1] = NEW[_k]
    _d["career_rows"][0][3] += CAREER_ADD[_k]


def e(x):
    return html.escape(x).replace("\n", "<br>")


def row(cells, cls=""):
    return "<tr>" + "".join(f'<td class="{cls}">{e(c)}</td>' for c in cells) + "</tr>"


def build(d, marker):
    ym = slot("DUR0", 92, "ym", marker, 9.5)
    p = []
    p.append(f'<h1>{e(d["title"])}</h1>')
    p.append(f'<h2>{e(d["s1"])}</h2><table>'
             f'<tr><th>{d["name"]}</th><td>{e(d["nm"])}</td><th>{d["gender"]}</th><td>{d["g"]}</td></tr>'
             f'<tr><th>{d["birth"]}</th><td>1982.01.09</td><th>{d["field"]}</th><td>{e(d["fld"])}</td></tr>'
             f'<tr><th>{d["org"]}</th><td>{e(d["orgv"])}</td><th>{d["grade"]}</th><td></td></tr>'
             f'<tr><th>{d["phone"]}</th><td>010-4523-6314</td><th>{d["career"]}</th><td>{ym}</td></tr>'
             f'<tr><th>{d["addr"]}</th><td colspan="3">{e(d["addrv"])}</td></tr></table>')
    p.append(f'<h2>{e(d["s2"])}</h2><table><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["eh"]) + "</tr>" + "".join(row(r) for r in d["edu"]) + "</table>")
    p.append(f'<h2>{e(d["s3"])}</h2><table><colgroup><col style="width:17%"><col style="width:18%"><col style="width:15%"><col></colgroup><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["ch"]) + "</tr>"
             + "".join("<tr>" + "".join(f'<td class="{"l" if i == 3 else ""}">{e(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in d["career_rows"]) + "</table>")
    p.append(f'<h2>{e(d["s4"])}</h2><table><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["th"]) + "</tr><tr><td>&nbsp;</td><td></td><td></td></tr></table>")
    p.append(f'<h2>{e(d["s5"])}</h2><table><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["cth"]) + "</tr>" + "".join(row(r) for r in d["certs"]) + "</table>")
    p.append(f'<h2>{e(d["s6"])}</h2><table><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["lh"]) + "</tr><tr><td>&nbsp;</td><td></td><td></td><td></td><td></td></tr></table>")
    p.append(f'<h2>{e(d["s7"])}</h2><table><tr>' + "".join(f"<th>{e(x)}</th>" for x in d["mh"]) + "</tr><tr><td>&nbsp;</td><td></td><td></td><td></td><td></td></tr></table>")
    hdr = ("<tr><th rowspan=\"2\" style=\"width:17%\">" + e(d["dh"][0]) + "</th><th rowspan=\"2\" style=\"width:7%\">" + e(d["dh"][1])
           + "</th><th rowspan=\"2\" style=\"width:8%\">" + e(d["dh"][2]) + "</th><th rowspan=\"2\" style=\"width:8%\">" + e(d["dh"][3])
           + "</th><th rowspan=\"2\" style=\"width:9%\">" + e(d["dh"][4]) + "</th><th colspan=\"5\">" + e(d["dh"][5]) + "</th></tr>"
           + "<tr>" + "".join(f"<th>{e(x)}</th>" for x in d["dh2"]) + "</tr>")
    p.append(f'<div class="wide"><h2>{e(d["detail"])}</h2><table class="detail">{hdr}'
             + "".join(row(r) for r in d["projects"]) + "</table></div>")
    return f'<!doctype html><html lang="{d["lang"]}"><head><meta charset="utf-8"><title>{e(d["title"])}</title><style>{CSS}</style></head><body>' + "".join(p) + "</body></html>"


if __name__ == "__main__":
    out = sys.argv[1]
    marker = sys.argv[2] if len(sys.argv) > 2 else ""
    for k in ("en", "ja"):
        with open(f"{out}/career_{k}.html", "w") as f:
            f.write(build(L[k], marker))
        dump_meta(f"{out}/meta_career_{k}.json")
