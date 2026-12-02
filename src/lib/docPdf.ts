import { PDFDocument, rgb } from 'pdf-lib';
import fontkit from '@pdf-lib/fontkit';
import SLOTS from './docSlots.json';

/** 경력 시작(애드인스토어 입사) — 이력서 총 경력 기산점. */
const CAREER_START = { year: 2010, month: 9 };

export function careerMonths(now: Date) {
  return (now.getFullYear() - CAREER_START.year) * 12 + (now.getMonth() + 1 - CAREER_START.month);
}

/** "16년 3개월" / 개월이 0이면 "17년" */
export function careerYearMonth(now = new Date()): string {
  const months = careerMonths(now);
  const y = Math.floor(months / 12);
  const m = months % 12;
  return m === 0 ? `${y}년` : `${y}년 ${m}개월`;
}

const years = (now: Date) => Math.floor(careerMonths(now) / 12);

/**
 * 정적 PDF 안에서 기간이 적힌 자리. 좌표는 pt, 쪽 위쪽 기준(pdftotext -bbox 값).
 * 원본 PDF를 다시 뽑으면 함께 맞춰야 한다.
 *  - orig/w: 원래 문자열과 그 폭(새 글꼴 크기를 원본 폭에 맞추는 데 사용)
 *  - align: left는 x에서 시작, center는 x를 가운데로 사용
 *  - clear: 지울 가로 범위(x 기준 왼쪽 여유, 전체 폭)
 */
interface Patch {
  page: number;
  x: number;
  top: number;
  w: number;
  h: number;
  orig: string;
  text: (now: Date) => string;
  align: 'left' | 'center';
  clear: { left: number; width: number };
  color: [number, number, number];
}

const Y = (now: Date) => `${years(now)}년`;

export const PATCHES: Record<string, Patch[]> = {
  '경력기술서_유지혁.pdf': [
    { page: 0, x: 402.2, top: 152.1, w: 51.35, h: 11.5, orig: '16년 1개월', text: careerYearMonth, align: 'center', clear: { left: 6, width: 63 }, color: [0, 0, 0] },
  ],
  '이력서_20261113.pdf': [
    { page: 0, x: 30, top: 32.8, w: 49.8, h: 17.06, orig: '16년차', text: (n) => `${Y(n)}차`, align: 'left', clear: { left: 0, width: 53 }, color: [0, 0, 0] },
    { page: 0, x: 230.6, top: 232.9, w: 42.7, h: 7.4, orig: '총 16년 2개월', text: (n) => `총 ${careerYearMonth(n)}`, align: 'center', clear: { left: 14, width: 56 }, color: [0.2, 0.6, 1] },
    { page: 0, x: 62.4, top: 511.3, w: 46.7, h: 8.0, orig: '총 16년 2개월', text: (n) => `총 ${careerYearMonth(n)}`, align: 'left', clear: { left: 0.5, width: 62 }, color: [1, 0.357, 0.357] },
    { page: 4, x: 55.6, top: 36.1, w: 23.1, h: 7.9, orig: '16년차', text: (n) => `${Y(n)}차`, align: 'left', clear: { left: 0, width: 26 }, color: [0, 0, 0] },
    { page: 4, x: 52.2, top: 177.8, w: 23.0, h: 8.0, orig: '16년차', text: (n) => `${Y(n)}차`, align: 'left', clear: { left: 0, width: 26 }, color: [0, 0, 0] },
  ],
  '포트폴리오_유지혁.pdf': [
    { page: 0, x: 137.1, top: 62.8, w: 18.2, h: 17.7, orig: '16년+', text: (n) => `${Y(n)}+`, align: 'left', clear: { left: 0, width: 21 }, color: [0.333, 0.333, 0.333] },
  ],
};

/* ---------- 영어·일본어 문서: 생성 시 비워 둔 자리(slot)에 연차를 채운다 ---------- */

interface Slot {
  id: string;
  page: number;
  /** 글자 시작 x, 글자 기준선 y(쪽 위쪽 기준), 글자 크기 — 모두 pt */
  x: number;
  base: number;
  fs: number;
  kind: 'ym' | 'y' | 'yplus';
  color: string;
}

const SLOT_DOC = /^(Resume|Career|Portfolio)_YuJihyeok_(en|ja)\.pdf$/;

function slotText(kind: Slot['kind'], lang: 'en' | 'ja', now: Date): string {
  const months = careerMonths(now);
  const y = Math.floor(months / 12);
  const m = months % 12;
  if (kind === 'y') return String(y);
  if (lang === 'ja') return kind === 'yplus' ? `${y}年+` : m === 0 ? `${y}年` : `${y}年${m}か月`;
  const yrs = (n: number) => `${n} ${n === 1 ? 'yr' : 'yrs'}`;
  if (kind === 'yplus') return `${y}+ yrs`;
  return m === 0 ? yrs(y) : `${yrs(y)} ${m} ${m === 1 ? 'mo' : 'mos'}`;
}

function hexToRgb(hex: string) {
  const n = parseInt(hex.replace('#', ''), 16);
  return rgb(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255);
}

/** 정적 PDF의 기간 표기를 now 기준으로 다시 써서 바이트를 만든다. 대상이 아닌 파일은 그대로 돌려준다. */
export async function buildDocPdf(fileName: string, pdfBytes: ArrayBuffer, fontBytes: ArrayBuffer, now = new Date()) {
  const patches = PATCHES[fileName];
  const slotMatch = SLOT_DOC.exec(fileName);
  if (!patches && !slotMatch) return new Uint8Array(pdfBytes);
  const doc = await PDFDocument.load(pdfBytes);
  doc.registerFontkit(fontkit);
  const font = await doc.embedFont(fontBytes, { subset: true });

  if (slotMatch) {
    const lang = slotMatch[2] as 'en' | 'ja';
    const key = `${slotMatch[1].toLowerCase()}_${lang}` as keyof typeof SLOTS;
    for (const sl of (SLOTS[key] ?? []) as Slot[]) {
      const page = doc.getPage(sl.page);
      page.drawText(slotText(sl.kind, lang, now), {
        x: sl.x,
        y: page.getHeight() - sl.base,
        size: sl.fs,
        font,
        color: hexToRgb(sl.color),
      });
    }
    return doc.save();
  }
  if (!patches) return new Uint8Array(pdfBytes);

  for (const p of patches) {
    const page = doc.getPage(p.page);
    const bottom = page.getHeight() - p.top - p.h;
    const startX = p.align === 'center' ? p.x - p.w / 2 : p.x;

    page.drawRectangle({
      x: startX - p.clear.left,
      y: bottom,
      width: p.clear.width,
      height: p.h,
      color: rgb(1, 1, 1),
    });

    // 원본 문자열의 폭에 맞춰 글꼴 크기를 정해, 앞뒤 글자와 간격이 어긋나지 않게 한다.
    const size = p.w / font.widthOfTextAtSize(p.orig, 1);
    const text = p.text(now);
    const width = font.widthOfTextAtSize(text, size);
    page.drawText(text, {
      x: p.align === 'center' ? p.x - width / 2 : p.x,
      y: bottom + p.h * 0.21,
      size,
      font,
      color: rgb(...p.color),
    });
  }
  return doc.save();
}

/** 클릭 시점에 PDF를 만들어 내려받게 한다. 실패하면 정적 파일 그대로 받게 한다. */
export async function downloadDocPdf(pdfUrl: string, fontUrl: string, fileName: string) {
  const save = (href: string) => {
    const a = document.createElement('a');
    a.href = href;
    a.download = fileName;
    document.body.appendChild(a);
    a.click();
    a.remove();
  };
  try {
    // 문서를 고쳐 다시 배포해도 브라우저 캐시(10분)의 옛 파일을 받지 않도록 매번 서버에 확인한다.
    const [pdfRes, fontRes] = await Promise.all([fetch(pdfUrl, { cache: 'no-cache' }), fetch(fontUrl)]);
    if (!pdfRes.ok || !fontRes.ok) throw new Error('fetch failed');
    const bytes = await buildDocPdf(fileName, await pdfRes.arrayBuffer(), await fontRes.arrayBuffer());
    const url = URL.createObjectURL(new Blob([bytes as BlobPart], { type: 'application/pdf' }));
    save(url);
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
  } catch {
    save(pdfUrl);
  }
}
