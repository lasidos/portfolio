"""포트폴리오 PDF(영어·일본어) HTML 생성. 실행: python3 scripts/docs/portfolio.py <out_dir> [marker]

한국어 원본(public/포트폴리오_유지혁.pdf)의 사실만 옮긴다. 연차 자리는 marker(기본: 빈 칸)로 둔다.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import dump_meta, slot  # noqa: E402

CSS = """
@page { size: A4; margin: 14mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Apple SD Gothic Neo","AppleSDGothicNeo","Hiragino Sans","Noto Sans KR",sans-serif; color:#1a1a1a; font-size:10px; line-height:1.5; margin:0; }
h1 { font-size:24px; margin:0 0 2px; font-weight:700; }
.sub { font-size:10.5px; color:#555; }
.links { font-size:10px; color:#1a56db; margin:4px 0 12px; }
.links span { margin-right:12px; }
.intro { background:#f6f7f9; border:1px solid #e3e5e8; border-radius:6px; padding:9px 12px; margin-bottom:14px; font-size:10.5px; }
h2 { font-size:15px; margin:4px 0 10px; font-weight:700; padding-left:8px; border-left:4px solid #2f6f4f; }
.card { border:1px solid #e1e3e7; border-radius:8px; padding:10px 14px 9px; margin-bottom:12px; page-break-inside:avoid; break-inside:avoid; box-shadow:0 1px 2px rgba(0,0,0,.05); }
.title { font-size:12px; font-weight:700; }
.title small { font-size:10px; font-weight:400; color:#666; margin-left:4px; }
.badge { display:inline-block; font-size:8.5px; font-weight:700; padding:1px 7px; border-radius:9px; margin-left:6px; vertical-align:1px; }
.b-live { background:#1f7a4d; color:#fff; }
.b-wip { background:#e5e7eb; color:#444; }
.desc { font-size:10px; color:#555; margin:2px 0 3px; }
.tech { font-size:9.5px; color:#1f7a4d; margin-bottom:3px; }
ul { margin:2px 0 3px; padding-left:15px; list-style:none; }
li { position:relative; margin:2px 0; font-size:10.5px; }
li:before { content:"▸"; position:absolute; left:-13px; color:#2f6f4f; font-size:9px; top:1px; }
.repo { font-size:9.5px; color:#1a56db; }
.foot { font-size:9.5px; color:#555; margin-top:6px; }
.slot { display:inline-block; width:56px; text-align:left; overflow:hidden; white-space:nowrap; vertical-align:top; }
"""

LINKS = ["github.com/lasidos", "github.com/myplatformkorea", "lasidos.github.io/portfolio", "tripvoice.co.kr"]

TECH = {
    "tcc": "Spring Boot · MyBatis · JPA · Next.js · Kafka · WebSocket/SSE · SAP JCo · GCP · MariaDB · Jenkins",
    "dj": "TypeScript · Node.js · React · REST API · Global error collection (js_error/js_rejection) monitoring",
    "pm": "Node.js · Express · SQLite · Capacitor · Cloudflare Tunnel · Claude API",
    "rd": "NestJS (REST·WebSocket·MQTT) · Prisma · zod · PostgreSQL · Docker · k6 load testing · TypeScript monorepo",
    "kc": "Node.js · Express · Anthropic Claude SDK · Session-based multi-room state management",
    "if": "Next.js 15 · TypeScript · Claude·OpenAI SDK · LLM engine, prompt, ranking and cost-tracking modules",
    "pk": "Node.js · Express API · Luxon (time zones) · PWA · Backtest/statistical verification",
    "tv": "Capacitor · Web SPA · Node.js API · Real-time location-based arrival alerts",
    "ac": "Java · Spring · REST API",
    "nt": "Python · Audio signal processing · AI-based transcription pipeline",
    "rp": "C# · Android · Java · Node.js · MSSQL/MySQL",
}
TECH_JA = dict(TECH)
TECH_JA["dj"] = "TypeScript · Node.js · React · REST API · グローバルエラー収集(js_error/js_rejection)モニタリング"
TECH_JA["pm"] = TECH["pm"]
TECH_JA["rd"] = "NestJS(REST·WebSocket·MQTT) · Prisma · zod · PostgreSQL · Docker · k6負荷テスト · TypeScriptモノレポ"
TECH_JA["kc"] = "Node.js · Express · Anthropic Claude SDK · セッションベースのマルチルーム状態管理"
TECH_JA["if"] = "Next.js 15 · TypeScript · Claude·OpenAI SDK · LLMエンジン・プロンプト・ランキング・コスト追跡モジュール"
TECH_JA["pk"] = "Node.js · Express API · Luxon(タイムゾーン) · PWA · バックテスト/統計検証"
TECH_JA["tv"] = "Capacitor · Web SPA · Node.js API · リアルタイム位置情報ベースの到着通知"
TECH_JA["nt"] = "Python · 音声信号処理 · AIベースの採譜パイプライン"

EN = {
    "lang": "en",
    "sub": "Yu Jihyeok · Full-Stack Engineer · ",
    "intro": "I aim to start from the business problem and carry it through design, implementation and operation myself. From large-scale real-time systems such as a manufacturing big data platform to personal services built quickly by orchestrating AI, these are the projects through which I have turned ideas into products that actually work.",
    "h2": "Featured projects",
    "repo": "Repo",
    "live": "Live",
    "foot": "More projects: lasidos.github.io/portfolio · Actively developing across 3 GitHub accounts (lasidos / myplatformkorea / mpk2023)",
    "cards": [
        dict(t="TCC Steel BDP-SCM", s="· Manufacturing big data integrated management platform / Full-stack development", d="2025.07 ~ Present · Real-time integrated monitoring of equipment, process, production and alarms", k="tcc", li=[
            "Cut core query response from 3–5 s to 0.2 s by improving the core lookup logic, and history query response from 20–30 s to 2.4 s by improving the query",
            "Developed server-sent events (SSE) for 1-second status updates, eased DB connection contention and raised the connection pool from 10 to 30",
            "Developed the real-time data visualization UI, plus admin, master data and permission management and a shared Excel upload/download module",
            "Built the batch scheduler and SAP integration"]),
        dict(t="Danjinote", s="· Real-estate information service / Planning, full-stack, development, launch, operation", b=("live", "iOS · Android · Web — developed, launched, operating"), d="Officially released on the App Store and Google Play · Entire app, API and monitoring built by orchestrating AI", k="dj", li=[
            "Planned, developed and deployed an apartment-complex information and notes service alone, and developed, launched and now operate it as iOS, Android and web apps",
            "Full-stack design spanning front end, API and operations monitoring, and built an automatic error-monitoring pipeline that collects and reviews runtime errors on the server"],
             r="Repo: github.com/lasidos/danjinote-app · danjinote-api · danjinote-monitor"),
        dict(t="PhraseMate", s="· English writing study app / Planning, full-stack, operation", b=("live", "iOS · Android · Web — developed, launched, operating"), d="phrasemate.co.kr · Writing study service with social login, push notifications and AI answer grading", k="pm", li=[
            "Handled planning through development, deployment and operation alone, and developed Kakao, Naver, Apple and Google social login and APNs push notifications",
            "Developed answer grading for English writing with the Claude API, and the Android and iOS apps on Capacitor (before store release)"],
             r="Live: phrasemate.co.kr"),
        dict(t="RoomDeck", s="· Unmanned lodging control platform / Architecture, back end", b=("wip", "Implemented · not deployed"), d="A pnpm monorepo spanning real-time control, check-in and owner/admin consoles · Personal project", k="rd", li=[
            "Composed the control console, owner, admin and guest apps plus an edge gateway (MQTT) simulator as a pnpm monorepo, managing domain types and event contracts as a single source of truth with shared-types (zod)",
            "Handled real-time control events with NestJS REST + WebSocket + MQTT broker adapters, and verified scalability and stability with Prisma schemas/migrations and k6 load tests"]),
        dict(t="kakaoClaude", s="· KakaoTalk open-chat Claude chatbot / Back end", b=("wip", "Implemented · not deployed"), d="A Claude-based conversation bot that separates and keeps conversation context per open-chat room · Personal project", k="kc", li=[
            "Developed a Claude chatbot backend that separates and keeps conversation context per KakaoTalk open-chat room — handled prompts and responses with the Anthropic SDK",
            "Designed session-based multi-room state management and message routing with Express — a case of connecting AI to a real service"],
             r="Repo: github.com/lasidos/kakao-claude-chatbot"),
        dict(t="InsightForge", s="· Multi-LLM orchestration app / Full stack", b=("wip", "Implemented · not deployed"), d="An LLM workflow application combining Claude and OpenAI · Personal project", k="if", li=[
            "Designed LLM orchestration modules myself, including prompt management, response ranking, token cost tracking and model debate",
            "Developed a multi-provider engine that selects and combines Claude and OpenAI for each purpose, with the auth and DB layers"]),
        dict(t="PreopenKR (GDR overnight tracking)", s="· Financial time-series data back end / Planning, full stack", b=("live", "Web live · prototype"), d="Tracks the overnight premium/discount of Korean GDRs (Samsung Electronics, SK hynix) listed in Frankfurt · Personal prototype project", k="pk", li=[
            "Handled time-series integrity such as Frankfurt (CEST)↔KST session mapping and joins with the Korean trading calendar, and designed an adapter structure that lets data vendors be swapped without downtime",
            "Detected anomalies and ensured integrity with 6 data quality gates (premium outliers, EUR/KRW refresh failures, ticker-mapping alerts)",
            "Verified the signal correlation with a 2-year backtest (Pearson 0.68–0.70) — built a data pipeline that checks results critically in numbers"],
             r="Repo: github.com/lasidos/preopenkr"),
        dict(t="TripVoice", s="· Overseas-travel phrases, itinerary and arrival-alert app / Planning, full stack", d="Capacitor-based iOS/Android + Web SPA cross-platform", k="tv", li=[
            "Planned, developed and deployed a cross-platform app that combines travel phrases, itinerary management and location-based arrival alerts",
            "Used AI to put together phrase content and multilingual handling logic quickly"],
             r="Live: tripvoice.co.kr · Repo: github.com/lasidos/TripVoice · tripvoice-api"),
        dict(t="API Center / Portal", s="· Java-based integrated API portal", k="ac", li=[
            "Designed and developed the portal backend that manages and documents the APIs of multiple services in one place"],
             r="Repo: github.com/lasidos/api-center · api_portal"),
        dict(t="Notium", s="· Platform converting audio / YouTube / images to sheet music", k="nt", li=[
            "Designed, with AI, a pipeline that converts diverse input sources into sheet music — a case combining domain knowledge (composition major) with technology"],
             r="Repo: github.com/lasidos/Notium"),
        dict(t="RPA · Business automation / Data collection pipelines", s="· Team lead / New development", k="rp", li=[
            "Developed RPA desktop apps that automate repetitive advertising and sales operations — about 9 years (2010–2019), and built data collection and processing pipelines",
            "Automated advertising operation processes and led the team"],
             r="Repo: github.com/lasidos/AptBot · AutoSelling · Crawling"),
    ],
}

JA = {
    "lang": "ja",
    "sub": "ユ・ジヒョク · Full-Stack Engineer · ",
    "intro": "ビジネス課題の定義から出発し、設計・実装・運用まで自ら完成させることを目指しています。製造ビッグデータプラットフォームのような大規模リアルタイムシステムから、AIをオーケストレーションして素早く構築した個人サービスまで、アイデアを実際に動く製品にしてきた代表プロジェクトを紹介します。",
    "h2": "代表プロジェクト",
    "repo": "Repo",
    "live": "Live",
    "foot": "その他のプロジェクト: lasidos.github.io/portfolio · GitHub 3アカウント(lasidos / myplatformkorea / mpk2023)で継続的に開発活動中",
    "cards": [
        dict(t="TCC Steel BDP-SCM", s="· 製造ビッグデータ統合管理プラットフォーム / フルスタック開発", d="2025.07 〜 在職中 · 設備・工程・生産・アラームのリアルタイム統合モニタリング", k="tcc", li=[
            "主要照会ロジックの改善で応答を3〜5秒から0.2秒へ、履歴照会クエリの改善で応答を20〜30秒から2.4秒へ短縮",
            "リアルタイムデータ送信(SSE)の開発で1秒単位の状態更新を実現し、DB接続の競合を緩和してコネクションプールを10から30に拡大",
            "リアルタイムデータ可視化UIを開発し、管理者・マスターデータ・権限管理およびExcelアップロード/ダウンロード共通モジュールを開発",
            "バッチスケジューラの構築、SAP連携"]),
        dict(t="Danjinote", s="· 不動産情報サービス / 企画・フルスタック・開発・リリース・運用", b=("live", "iOS · Android · Web 開発・リリース・運用中"), d="App Store · Google Play 正式リリース · アプリ・API・モニタリングの全過程をAIオーケストレーションで開発", k="dj", li=[
            "マンション団地の情報探索・記録サービスを企画から開発・配布まで単独で行い、iOS・Android・Webアプリとして開発・リリース・運用中",
            "フロント・API・運用モニタリングを網羅するフルスタック設計、ランタイムエラーをサーバーに収集・点検する自動エラーモニタリングパイプラインを構築"],
             r="Repo: github.com/lasidos/danjinote-app · danjinote-api · danjinote-monitor"),
        dict(t="PhraseMate", s="· 英作文学習アプリ / 企画・フルスタック・運用", b=("live", "iOS · Android · Web 開発・リリース・運用中"), d="phrasemate.co.kr · ソーシャルログイン・プッシュ通知・AI解答判定を備えた英作文学習サービス", k="pm", li=[
            "企画から開発・配布・運用まで単独で行い、Kakao・Naver・Apple・Googleのソーシャルログインとと APNsプッシュ通知を開発",
            "Claude APIで英作文の解答を判定する機能と、CapacitorベースのAndroid・iOSアプリを開発(ストアリリース前)"],
             r="Live: phrasemate.co.kr"),
        dict(t="RoomDeck", s="· 宿泊無人管制プラットフォーム / アーキテクチャ・バックエンド", b=("wip", "実装完了 · 未配布"), d="リアルタイム管制・チェックイン・オーナー/管理者コンソールを網羅するpnpmモノレポ · 個人プロジェクト", k="rd", li=[
            "管制コンソール・オーナー・管理者・宿泊客の4アプリとエッジゲートウェイ(MQTT)シミュレーターをpnpmモノレポで構成し、shared-types(zod)でドメイン型とイベント契約を単一の信頼できる情報源として管理",
            "NestJSのREST+WebSocket+MQTTブローカーアダプターでリアルタイム管制イベントを処理し、Prismaスキーマ・マイグレーションとk6負荷テストで拡張性・安定性を検証"]),
        dict(t="kakaoClaude", s="· カカオトーク オープンチャット Claudeチャットボット / バックエンド", b=("wip", "実装完了 · 未配布"), d="オープンチャットの部屋ごとに会話の文脈を分離・維持するClaudeベースの会話ボット · 個人プロジェクト", k="kc", li=[
            "カカオトークのオープンチャットの部屋ごとに会話コンテキストを分離・維持するClaudeチャットボットのバックエンドを開発 — Anthropic SDKでプロンプト・応答を処理",
            "Expressセッションベースのマルチルーム状態管理とメッセージルーティングを設計 — AIを実際のサービスにつなげた事例"],
             r="Repo: github.com/lasidos/kakao-claude-chatbot"),
        dict(t="InsightForge", s="· マルチLLMオーケストレーションアプリ / フルスタック", b=("wip", "実装完了 · 未配布"), d="ClaudeとOpenAIを組み合わせたLLMワークフローアプリケーション · 個人プロジェクト", k="if", li=[
            "プロンプト管理・応答ランキング・トークンコスト追跡・モデルディベート(debate)などのLLMオーケストレーションモジュールを自ら設計",
            "ClaudeとOpenAIを目的に合わせて選択・組み合わせるマルチプロバイダーエンジンと、認証・DB層を開発"]),
        dict(t="PreopenKR (GDR夜間追跡)", s="· 金融時系列データバックエンド / 企画・フルスタック", b=("live", "Web運用中 · プロトタイプ"), d="フランクフルト上場の韓国GDR(サムスン電子・SKハイニックス)の夜間乖離率を追跡 · 個人プロトタイププロジェクト", k="pk", li=[
            "フランクフルト(CEST)↔KSTセッションマッピングや韓国取引日カレンダーとの結合など時系列データの整合性を処理し、データベンダーを無停止で交換できるアダプター構造を設計",
            "6種のデータ品質ゲート(乖離率の外れ値・EUR/KRW更新失敗・ティッカーマッピング警報)で異常を検知し、整合性を担保",
            "2年間のバックテストでシグナル相関を検証(Pearson 0.68〜0.70) — 結果を数値で批判的に検証するデータパイプラインを開発"],
             r="Repo: github.com/lasidos/preopenkr"),
        dict(t="TripVoice", s="· 海外旅行会話・日程・到着通知の統合アプリ / 企画・フルスタック", d="CapacitorベースのiOS/Android + Web SPAクロスプラットフォーム", k="tv", li=[
            "旅行会話・日程管理・位置情報ベースの到着通知を一つにまとめたクロスプラットフォームアプリを企画–開発–配布",
            "AIを活用して会話コンテンツと多言語処理ロジックを素早く構成"],
             r="Live: tripvoice.co.kr · Repo: github.com/lasidos/TripVoice · tripvoice-api"),
        dict(t="API Center / Portal", s="· JavaベースのAPI統合ポータル", k="ac", li=[
            "複数サービスのAPIを統合管理・文書化するポータルのバックエンドを設計・開発"],
             r="Repo: github.com/lasidos/api-center · api_portal"),
        dict(t="Notium", s="· 音源/YouTube/画像 → 楽譜変換統合プラットフォーム", k="nt", li=[
            "さまざまな入力ソースを楽譜に変換するパイプラインをAIと組み合わせて設計 — ドメイン知識(作曲専攻)と技術を組み合わせた事例"],
             r="Repo: github.com/lasidos/Notium"),
        dict(t="RPA · 業務自動化 / データ収集パイプライン", s="· チームリード / 新規開発", k="rp", li=[
            "広告・営業運営の反復業務を自動化する業務自動化デスクトップアプリ(RPA)を開発 — 約9年(2010〜2019)、データ収集・加工パイプラインを構築",
            "広告運営プロセスの自動化とチームリード"],
             r="Repo: github.com/lasidos/AptBot · AutoSelling · Crawling"),
    ],
}
JA["cards"][2]["li"][0] = "企画から開発・配布・運用まで単独で行い、Kakao・Naver・Apple・Googleのソーシャルログインと APNsプッシュ通知を開発"


def card(c, tech):
    h = [f'<div class="card"><div class="title">{html.escape(c["t"])}']
    h.append(f'<small>{html.escape(c["s"])}</small>')
    if "b" in c:
        h.append(f'<span class="badge b-{c["b"][0]}">{html.escape(c["b"][1])}</span>')
    h.append("</div>")
    if "d" in c:
        h.append(f'<div class="desc">{html.escape(c["d"])}</div>')
    h.append(f'<div class="tech">{html.escape(tech[c["k"]])}</div>')
    h.append("<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in c["li"]) + "</ul>")
    if "r" in c:
        h.append(f'<div class="repo">{html.escape(c["r"])}</div>')
    h.append("</div>")
    return "".join(h)


def build(d, tech, marker):
    slot_html = slot("DUR0", 56, "yplus", marker, 10.5, "#555555")
    body = [
        "<h1>Portfolio</h1>",
        f'<div class="sub">{html.escape(d["sub"])}{slot_html}</div>',
        '<div class="links">' + "".join(f"<span>{x}</span>" for x in LINKS) + "</div>",
        f'<div class="intro">{html.escape(d["intro"])}</div>',
        f'<h2>{html.escape(d["h2"])}</h2>',
    ] + [card(c, tech) for c in d["cards"]] + [f'<div class="foot">{html.escape(d["foot"])}</div>']
    return f'<!doctype html><html lang="{d["lang"]}"><head><meta charset="utf-8"><title>Portfolio</title><style>{CSS}</style></head><body>' + "\n".join(body) + "</body></html>"


if __name__ == "__main__":
    out = sys.argv[1]
    marker = sys.argv[2] if len(sys.argv) > 2 else ""
    for d, tech in ((EN, TECH), (JA, TECH_JA)):
        with open(f"{out}/portfolio_{d['lang']}.html", "w") as f:
            f.write(build(d, tech, marker))
        dump_meta(f"{out}/meta_portfolio_{d['lang']}.json")
