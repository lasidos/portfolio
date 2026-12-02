import type { Locale } from '../persons/types';

/** 이모지 국기는 Windows에서 글자(KR, JP)로 보이므로 SVG로 직접 그린다. */
const trigram = (cx: number, cy: number, rot: number, broken: boolean[]) => (
  <g transform={`rotate(${rot} ${cx} ${cy})`} fill="#111">
    {broken.map((b, i) => {
      const y = cy - 1.9 + i * 1.9;
      return b ? (
        <g key={i}>
          <rect x={cx - 2.6} y={y} width={2.2} height={0.95} />
          <rect x={cx + 0.4} y={y} width={2.2} height={0.95} />
        </g>
      ) : (
        <rect key={i} x={cx - 2.6} y={y} width={5.2} height={0.95} />
      );
    })}
  </g>
);

function KR() {
  return (
    <>
      <rect width="36" height="24" fill="#fff" />
      <circle cx="18" cy="12" r="6" fill="#0047a0" />
      <path d="M12 12a6 6 0 0 1 12 0a3 3 0 0 1-6 0a3 3 0 0 0-6 0z" fill="#cd2e3a" />
      {trigram(8, 5.2, -33.7, [false, false, false])}
      {trigram(28, 18.8, -33.7, [true, true, true])}
      {trigram(28, 5.2, 33.7, [true, false, true])}
      {trigram(8, 18.8, 33.7, [false, true, false])}
    </>
  );
}

function US() {
  const h = 24 / 13;
  return (
    <>
      <rect width="36" height="24" fill="#fff" />
      {Array.from({ length: 7 }, (_, i) => (
        <rect key={i} y={i * 2 * h} width="36" height={h} fill="#b22234" />
      ))}
      <rect width="15" height={7 * h} fill="#3c3b6e" />
      {Array.from({ length: 4 }, (_, r) =>
        Array.from({ length: 5 }, (_, c) => (
          <circle key={`${r}-${c}`} cx={1.8 + c * 2.9} cy={1.8 + r * 2.7} r="0.55" fill="#fff" />
        )),
      )}
    </>
  );
}

function JP() {
  return (
    <>
      <rect width="36" height="24" fill="#fff" />
      <circle cx="18" cy="12" r="7.2" fill="#bc002d" />
    </>
  );
}

export function Flag({ locale, size = 22 }: { locale: Locale; size?: number }) {
  return (
    <svg
      className="tp-flag"
      viewBox="0 0 36 24"
      width={size * 1.5}
      height={size}
      role="img"
      aria-hidden="true"
      focusable="false"
    >
      <defs>
        <clipPath id={`flag-clip-${locale}`}>
          <rect width="36" height="24" rx="3" />
        </clipPath>
      </defs>
      <g clipPath={`url(#flag-clip-${locale})`}>
        {locale === 'ko' ? <KR /> : locale === 'en' ? <US /> : <JP />}
        <rect width="36" height="24" rx="3" fill="none" stroke="rgba(25,31,40,.18)" />
      </g>
    </svg>
  );
}
