"""스킬 인벤토리(한국어) PDF용 HTML 생성. 실행: python3 scripts/docs/skill_ko.py <out_dir>
이후 node scripts/docs/render.mjs <out_dir> 로 PDF를 만들고 public/스킬인벤토리_유지혁.pdf 로 복사한다.
원본 편집 파일이 없어 기존 PDF의 내용·모양을 그대로 옮겼고, 운영환경 관련 항목만 보강했다.
"""
import html
import os
import sys

CSS = """
@page { size: A4; margin: 12mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Apple SD Gothic Neo","Noto Sans KR",sans-serif; color:#222; font-size:10.5px; line-height:1.5; margin:0; }
h1 { font-size:22px; margin:0 0 8px; letter-spacing:-.01em; }
.sub { color:#555; font-size:10.5px; margin:0 0 4px; }
h2 { font-size:14px; margin:16px 0 6px; }
table { width:100%; border-collapse:collapse; margin-bottom:6px; table-layout:fixed; }
th, td { border:1px solid #ddd; padding:5px 9px; vertical-align:middle; text-align:left; }
th { background:#f3f4f6; font-weight:700; text-align:center; }
td.k { font-weight:700; }
td.c { text-align:center; }
.hi { color:#f5a000; font-weight:700; }
.mid { color:#555; }
.note { color:#555; font-size:9.5px; margin:4px 0 0; }
.foot { margin-top:14px; font-size:9.5px; color:#333; }
"""

STACK = [
    ["프로그래밍 언어", "Java, C#, TypeScript, JavaScript, Python, SQL", "상", "전 프로젝트 공통"],
    ["Back-End", "Spring Boot, ASP.NET, Node.js·Express, NestJS, MyBatis, JPA", "상", "TCC BDP-SCM, 잡코리아, Smart36, RoomDeck"],
    ["Front-End", "React, React Native, Next.js, TypeScript, Vite, PWA, jQuery, DevExpress(WinForms UI)", "상", "TCC BDP-SCM, 단지노트, TripVoice, 그린에코스"],
    ["실시간·메시징", "Kafka, WebSocket, SSE, MQTT, GCP Pub/Sub", "상", "TCC BDP-SCM 실시간 모니터링, RoomDeck"],
    ["Database·ORM", "Oracle, MSSQL, MySQL·MariaDB, PostgreSQL, Prisma, Hibernate, Entity Framework, Dapper", "상", "제조·CRM·금융 데이터 전반"],
    ["AI·LLM", "Claude(Anthropic SDK), Claude Code, Cursor, OpenAI SDK, Vertex AI, LLM 오케스트레이션·프롬프트 설계", "상", "kakaoClaude, InsightForge, 영작메이트"],
    ["Cloud·Infra", "GCP, AWS, Docker, Jenkins, k6(부하테스트), 온프레미스", "중", "TCC BDP-SCM 배포·운영, KT CRM, 잡코리아, RoomDeck"],
    ["모니터링·운영", "Jennifer(APM) 실시간 로그 분석, GA 태깅, VDI·로드밸런서 환경", "중", "잡코리아"],
    ["아키텍처", "REST API, MSA, 이벤트 드리븐, 모노레포(pnpm), SAP JCo 연동", "상", "TCC BDP-SCM, RoomDeck"],
    ["Mobile", "React Native, Android, Capacitor, Kotlin, Swift", "중", "Smart36, 단지노트, TripVoice, 영작메이트"],
    ["협업·도구", "Git·GitHub·GitLab, SVN, Jira, Trello, Slack, Teams, RedMine", "상", "전 프로젝트 공통"],
]
DOMAIN = [
    ["제조·산업", "빅데이터 플랫폼(BDP)·MES — 설비·공정·생산·품질·알람 실시간 통합 관리, MES 인터페이스·데이터마트 신규 개발"],
    ["이커머스·CRM", "채용 플랫폼(잡코리아), 교육·문서·품질 CRM, 보험/금융 결제 시스템"],
    ["금융 데이터", "시계열 데이터 파이프라인, 데이터 품질 게이트·이상 감지, 백테스트 통계 검증"],
    ["보안·인증", "OTP 기반 보안 인증, Windows 잠금화면 연동"],
    ["자동화·RPA", "업무 자동화 데스크톱 앱(RPA), 데이터 수집·가공 파이프라인 (약 9년, 2010~2019)"],
]
CERT = [
    ["자격증", "SQL 개발자(SQLD)", "한국데이터산업진흥원 / 2024.06"],
    ["자격증", "1종 보통 운전면허", "경찰청 / 2002.01"],
    ["학력", "대진대학교 작곡과 (중퇴)", "2001.03 ~ 2006.03"],
]


def e(x):
    return html.escape(x)


def build():
    p = ['<h1>스킬 인벤토리 (Skill Inventory)</h1>',
         '<p class="sub">유지혁 · Full-Stack Engineer · 총 경력 16년 1개월</p>',
         '<p class="sub">010-4523-6314 &nbsp;&nbsp; lasidos@naver.com &nbsp;&nbsp; github.com/lasidos</p>',
         '<h2>1. 기술 스택</h2><table><colgroup><col style="width:17%"><col><col style="width:8%"><col style="width:33%"></colgroup>'
         '<tr><th>구분</th><th>보유 기술</th><th>숙련도</th><th>주요 활용</th></tr>']
    for k, v, lv, use in STACK:
        cls = "hi" if lv == "상" else "mid"
        p.append(f'<tr><td class="k">{e(k)}</td><td>{e(v)}</td><td class="c"><span class="{cls}">{lv}</span></td><td>{e(use)}</td></tr>')
    p.append('</table><p class="note">※ 숙련도 — 상: 실무 주도·설계 가능 / 중: 프로젝트 적용 경험</p>')
    p.append('<h2>2. 도메인 경험</h2><table><colgroup><col style="width:17%"><col></colgroup><tr><th>도메인</th><th>주요 경험</th></tr>')
    for k, v in DOMAIN:
        p.append(f'<tr><td class="k c">{e(k)}</td><td>{e(v)}</td></tr>')
    p.append('</table>')
    p.append('<h2>3. 자격 · 학력</h2><table><colgroup><col style="width:17%"><col><col style="width:30%"></colgroup><tr><th>구분</th><th>내용</th><th>기관 / 일자</th></tr>')
    for k, v, o in CERT:
        p.append(f'<tr><td class="k c">{e(k)}</td><td>{e(v)}</td><td>{e(o)}</td></tr>')
    p.append('</table><p class="foot">본 문서의 기재 사항은 사실과 다름없음을 확인합니다. — 유지혁</p>')
    return '<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스킬 인벤토리</title><style>' + CSS + '</style></head><body>' + "".join(p) + '</body></html>'


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with open(f"{out}/skill_ko.html", "w", encoding="utf-8") as f:
        f.write(build())
