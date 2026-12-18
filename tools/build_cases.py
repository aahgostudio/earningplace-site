#!/usr/bin/env python3
"""ritz/cases/cases.json -> /ritz/cases 카드 + 홈 '직접 다녀온 현장' 3개 + sitemap lastmod.
순서: json에 적힌 순서 그대로 (맨 앞 = 가장 먼저 보임). 새 사례는 정기(regular) 먼저, 그다음 최신순으로 끼워 넣을 것."""
import json, re, html, datetime, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
cases = json.loads((R/'ritz/cases/cases.json').read_text(encoding='utf-8'))
e = html.escape
def region(a):
    if '울산' in a: return 'ulsan'
    if '창원' in a or '마산' in a or '진해' in a: return 'changwon'
    if '김해' in a: return 'gimhae'
    if '양산' in a: return 'yangsan'
    return 'busan'
def card(c):
    b = '<span class="b1">Before</span><span class="b2">After</span>' if c.get('badges') else ''
    if c.get('video'): b += '<span class="vb">▶ 영상 있음</span>'
    return (f'    <a class="case" data-t="{" ".join(c["t"])}" data-r="{region(c["area"])}" href="{e(c["href"])}" target="_blank" rel="noopener">\n'
            f'      <div class="ph"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}" loading="lazy">{b}</div>\n'
            f'      <div class="bd"><div class="meta"><span class="tag">{e(c["tag"])}</span><span class="area">{e(c["area"])}</span></div>\n'
            f'      <h3>{e(c["title"])}</h3>\n      <p>{e(c["desc"])}</p>\n      <span class="more">{e(c.get("more","작업 보기 →"))}</span></div>\n    </a>\n')
V = json.loads((R/'ritz/cases/videos.json').read_text(encoding='utf-8'))
def reel(v):
    return (f'    <div class="reel"><video src="/video/cases/{v["id"]}.mp4" poster="/video/cases/{v["id"]}.jpg" muted loop playsinline preload="metadata"></video>'
            f'<span class="live">▶ 현장 영상</span><div class="rc"><span class="tag">{e(v["tag"])}</span><b>{e(v["title"])}</b><i>{e(v["note"])}</i></div></div>\n')
def fill_reels(t, n=None):
    vs = V if n is None else V[:n]
    return re.sub(r'(<div class="reels">\n).*?(  </div><!--/reels-->)', lambda m: m.group(1)+''.join(reel(v) for v in vs)+m.group(2), t, flags=re.S)
def hcard(c):
    return (f'    <a class="hcase" href="/ritz/cases/"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}">'
            f'<div><span class="tag" style="--cl:var(--ritz-l);--c:var(--ritz)">{e(c["tag"])}</span><h3>{e(c["title"])}</h3></div></a>\n')
p = R/'ritz/cases/index.html'; s = p.read_text(encoding='utf-8')
s = re.sub(r'(<div class="cases">\n).*?(  </div>\n  <div class="morebox">)', lambda m: m.group(1)+''.join(card(c) for c in cases)+m.group(2), s, flags=re.S)
s = fill_reels(s)
from collections import Counter
RC = Counter(region(c['area']) for c in cases)
for k in ['busan','ulsan','changwon','gimhae','yangsan']:
    s = re.sub(r'(<button data-r="'+k+r'">[^<]*<i>)\d*(</i>)', lambda m: m.group(1)+str(RC.get(k,0))+m.group(2), s)
s = re.sub(r'(<button class="on" data-r="all">[^<]*<i>)\d*(</i>)', lambda m: m.group(1)+str(len(cases))+m.group(2), s)
p.write_text(s, encoding='utf-8')
h = R/'index.html'; t = h.read_text(encoding='utf-8')
t = re.sub(r'(<div class="hcases">\n).*?(  </div><!--/hcases-->)', lambda m: m.group(1)+''.join(hcard(c) for c in cases[:3])+m.group(2), t, flags=re.S)
t = fill_reels(t, 4)
h.write_text(t, encoding='utf-8')
rz = R/'ritz/index.html'; rt = rz.read_text(encoding='utf-8')
rt = re.sub(r'(<div class="hcases">\n).*?(  </div><!--/hcases-->)', lambda m: m.group(1)+''.join(hcard(c) for c in cases[:3])+m.group(2), rt, flags=re.S)
rt = fill_reels(rt, 4)
rz.write_text(rt, encoding='utf-8')

# /ritz 입주·이사·리모델링 칸 (t에 move)
MV=[c for c in cases if 'move' in c['t']]
MVV=set(c.get('video') for c in MV if c.get('video'))
def hcard_mv(c):
    return (f'    <a class="hcase" href="/ritz/cases/?f=move"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}" loading="lazy">'
            f'<div><span class="tag" style="--cl:var(--ritz-l);--c:var(--ritz)">{e(c["tag"])}</span><h3>{e(c["title"])}</h3></div></a>\n')
rt = rz.read_text(encoding='utf-8')
rt = re.sub(r'(<div class="hcases mv">\n).*?(  </div><!--/hcases-mv-->)', lambda m: m.group(1)+''.join(hcard_mv(c) for c in MV[:6])+m.group(2), rt, flags=re.S)
rt = re.sub(r'(<div class="reels mv">\n).*?(  </div><!--/reels-mv-->)', lambda m: m.group(1)+''.join(reel(v) for v in V if v['id'] in MVV)+m.group(2), rt, flags=re.S)
rz.write_text(rt, encoding='utf-8')
today = datetime.date.today().isoformat()
sm = R/'sitemap.xml'; x = sm.read_text(encoding='utf-8')
x = re.sub(r'(<loc>https://earningplace.kr/ritz/cases/</loc><lastmod>)[^<]+', r'\g<1>'+today, x)
x = re.sub(r'(<loc>https://earningplace.kr/</loc><lastmod>)[^<]+', r'\g<1>'+today, x)
sm.write_text(x, encoding='utf-8')
print(f'built {len(cases)} cases')
