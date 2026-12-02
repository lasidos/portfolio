"""문서 생성 공통: 연차 자리(slot)와 그 메타를 다룬다."""
import json

_meta = {}


def slot(sid, width_px, kind, marker, fs_px, color="#222222"):
    """연차 자리. marker 가 있으면 좌표 측정용(작은 글씨로 보임), 없으면 비워 둔다(PDF에 글자가 남지 않는다).

    inline-block 이지만 overflow 를 막지 않아 baseline 이 주변 글자와 같다. 폭은 width_px 로 고정.
    kind: ym(16년 3개월) | y(16) | yplus(16+) 같은 표기 종류. 실제 문구는 src/lib/docPdf.ts 가 언어별로 만든다.
    fs_px: 주변 글자 크기(px). 덮어쓸 글자 크기가 된다.
    """
    _meta[sid] = dict(cw=round(width_px * 0.75, 2), kind=kind, fs=round(fs_px * 0.75, 2), color=color)
    inner = f'<span style="font-size:5px;line-height:1;color:#000">{sid}</span>' if marker else ""
    return f'<span class="slot" id="{sid}" style="display:inline-block;width:{width_px}px;white-space:nowrap">{inner}</span>'


def dump_meta(path):
    with open(path, "w") as f:
        json.dump(_meta, f, ensure_ascii=False)
    _meta.clear()
