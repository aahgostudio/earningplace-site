#!/usr/bin/env python3
"""clean/cases/cases.json -> /ritz/cases 카드 + 홈 '직접 다녀온 현장' 3개 + sitemap lastmod.
순서: json에 적힌 순서 그대로 (맨 앞 = 가장 먼저 보임). 새 사례는 정기(regular) 먼저, 그다음 최신순으로 끼워 넣을 것."""
import json, re, html, datetime, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
cases = json.loads((R/'clean/cases/cases.json').read_text(encoding='utf-8'))
e = html.escape
def region(a):
    if '울산' in a: return 'ulsan'
    if '창원' in a or '마산' in a or '진해' in a: return 'changwon'
    if '김해' in a: return 'gimhae'
    if '양산' in a: return 'yangsan'
    return 'busan'
GU = '해운대구|부산진구|수영구|동래구|연제구|금정구|강서구|사하구|사상구|영도구|기장군|남구|북구|동구|서구|중구'
DONG = {'재송동':'해운대구','우동':'해운대구','좌동':'해운대구','양정동':'부산진구','전포동':'부산진구','범일동':'동구','망미동':'수영구','민락동':'수영구','연산동':'연제구','초량동':'동구','좌천동':'동구','당리동':'사하구','대연동':'남구','생곡동':'강서구','명지동':'강서구'}
CITY = {'ulsan':'울산','changwon':'창원권','gimhae':'김해','yangsan':'양산'}
def gu(c):
    """카드 지역 묶음: 부산은 구 단위, 그 외는 시 단위."""
    a = c['area']; r = region(a)
    if r != 'busan': return CITY[r]
    m = re.search(GU, a)
    if m: return m.group(0)
    return next((v for k, v in DONG.items() if k in a), '부산 기타')
def loc(c):
    """사진 위 📍 칩: area 앞부분(· 앞), '부산 ' 접두어는 뺌."""
    p = c['area'].split(' · ')[0].strip()
    q = re.sub(r'^부산 ', '', p)
    return q if re.search(r'[구동군읍면]$|[구동] ', q) else p
def region_of_gu(k):
    return next((r for r, n in CITY.items() if n == k), 'busan')
def card(c):
    b = '<span class="b1">Before</span><span class="b2">After</span>' if c.get('badges') else ''
    b += f'<span class="loc{"" if c.get("badges") else " tl"}">📍 {e(loc(c))}</span>'
    if c.get('video'): b += '<span class="vb">▶ 영상 있음</span>'
    return (f'    <a class="case" data-t="{" ".join(c["t"])}" data-r="{region(c["area"])}" data-g="{e(gu(c))}" href="{e(c["href"])}" target="_blank" rel="noopener">\n'
            f'      <div class="ph"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}" loading="lazy">{b}</div>\n'
            f'      <div class="bd"><div class="meta"><span class="tag">{e(c["tag"])}</span><span class="area">{e(c["area"])}</span></div>\n'
            f'      <h3>{e(c["title"])}</h3>\n      <p>{e(c["desc"])}</p>\n      <span class="more">{e(c.get("more","작업 보기 →"))}</span></div>\n    </a>\n')
V = json.loads((R/'clean/cases/videos.json').read_text(encoding='utf-8'))
def reel(v):
    return (f'    <div class="reel"><video src="/video/cases/{v["id"]}.mp4" poster="/video/cases/{v["id"]}.jpg" muted loop playsinline preload="metadata"></video>'
            f'<span class="live">▶ 현장 영상</span><div class="rc"><span class="tag">{e(v["tag"])}</span><b>{e(v["title"])}</b><i>{e(v["note"])}</i></div></div>\n')
def fill_reels(t, n=None):
    vs = V if n is None else V[:n]
    return re.sub(r'(<div class="reels">\n).*?(  </div><!--/reels-->)', lambda m: m.group(1)+''.join(reel(v) for v in vs)+m.group(2), t, flags=re.S)
def hcard(c):
    return (f'    <a class="hcase" href="/clean/cases/"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}">'
            f'<div><span class="tag" style="--cl:var(--ritz-l);--c:var(--ritz)">{e(c["tag"])}</span><h3>{e(c["title"])}</h3></div></a>\n')
p = R/'clean/cases/index.html'; s = p.read_text(encoding='utf-8')
s = re.sub(r'(<div class="cases">\n).*?(  </div>\n  <div class="morebox">)', lambda m: m.group(1)+''.join(card(c) for c in cases)+m.group(2), s, flags=re.S)
s = fill_reels(s)
from collections import Counter
RC = Counter(region(c['area']) for c in cases)
for k in ['busan','ulsan','changwon','gimhae','yangsan']:
    s = re.sub(r'(<button data-r="'+k+r'">[^<]*<i>)\d*(</i>)', lambda m: m.group(1)+str(RC.get(k,0))+m.group(2), s)
s = re.sub(r'(<button class="on" data-r="all">[^<]*<i>)\d*(</i>)', lambda m: m.group(1)+str(len(cases))+m.group(2), s)

# 지역별 현장 현황 (같은 현장 폴더는 1곳으로 셈)
SITES = {}
for c in cases:
    SITES.setdefault(c.get('src') or c['id'], c)
SL = list(SITES.values())
GC = Counter(gu(c) for c in SL); RS = Counter(region(c['area']) for c in SL)
def bars(keys, mx):
    out = ''
    for k in keys:
        r = next(region(c['area']) for c in SL if gu(c) == k)
        out += (f'<button type="button" data-g="{e(k)}" data-r="{r}"><span class="gl">{e(k)}</span>'
                f'<span class="gb"><i style="width:{max(6, round(GC[k]*100/mx))}%"></i></span><span class="gn">{GC[k]}</span></button>')
    return out
bk = sorted([k for k in GC if region_of_gu(k) == 'busan'], key=lambda k: (k == '부산 기타', -GC[k], k))
ok = [CITY[r] for r in ['ulsan','changwon','gimhae','yangsan'] if GC.get(CITY[r])]
mx = max(GC.values())
rec = sorted(SL, key=lambda c: c.get('date',''), reverse=True)[:5]
latest = rec[0].get('date','')
def md(d): return f'{int(d[5:7])}.{int(d[8:10])}' if d else ''
lis = ''.join(f'<li{" class=\"new\"" if c.get("date")==latest else ""}><i>{md(c.get("date",""))}</i>{e(loc(c) if region(c["area"])=="busan" else c["area"].split(" · ")[0])}<span>{e(c["tag"])}</span></li>' for c in rec)
sumb = ''.join(f'<button type="button" data-rr="{r}"><b>{RS.get(r,0)}</b><span>{n}</span></button>' for r, n in [('busan','부산'),('ulsan','울산'),('changwon','창원권'),('gimhae','김해'),('yangsan','양산')])
blk = (f'<div class="rs-top"><b>📍 지금까지 기록한 현장 <em>{len(SL)}</em>곳</b><span>최근 업데이트 {md(latest)}</span></div>'
       f'<div class="rs-sum">{sumb}</div>'
       f'<div class="rs-h">부산 구별</div><div class="rs-bars">{bars(bk, mx)}</div>'
       + (f'<div class="rs-h">울산 · 경남</div><div class="rs-bars">{bars(ok, mx)}</div>' if ok else '')
       + f'<div class="rs-recent"><b class="rs-h" style="margin:0">최근 다녀온 곳</b><ul>{lis}</ul></div>'
       f'<p class="rs-note">막대를 누르면 그 지역 사례만 모아 보여드려요.</p>')
s = re.sub(r'(<div class="rstat">)<!--rstat-->.*?(</div><!--/rstat-->)', lambda m: m.group(1)+'<!--rstat-->'+blk+m.group(2), s, flags=re.S)
p.write_text(s, encoding='utf-8')
h = R/'index.html'; t = h.read_text(encoding='utf-8')
t = re.sub(r'(<div class="hcases">\n).*?(  </div><!--/hcases-->)', lambda m: m.group(1)+''.join(hcard(c) for c in cases[:3])+m.group(2), t, flags=re.S)
t = fill_reels(t, 4)
h.write_text(t, encoding='utf-8')
rz = R/'clean/index.html'; rt = rz.read_text(encoding='utf-8')
rt = re.sub(r'(<div class="hcases">\n).*?(  </div><!--/hcases-->)', lambda m: m.group(1)+''.join(hcard(c) for c in cases[:3])+m.group(2), rt, flags=re.S)
rt = fill_reels(rt, 4)
rz.write_text(rt, encoding='utf-8')

# /ritz 입주·이사·리모델링 칸 (t에 move)
MV=[c for c in cases if 'move' in c['t']]
MVV=set(c.get('video') for c in MV if c.get('video'))
def hcard_mv(c):
    return (f'    <a class="hcase" href="/clean/cases/?f=move"><img src="/img/cases/{c["img"]}.jpg" alt="{e(c["title"])}" loading="lazy">'
            f'<div><span class="tag" style="--cl:var(--ritz-l);--c:var(--ritz)">{e(c["tag"])}</span><h3>{e(c["title"])}</h3></div></a>\n')
rt = rz.read_text(encoding='utf-8')
rt = re.sub(r'(<div class="hcases mv">\n).*?(  </div><!--/hcases-mv-->)', lambda m: m.group(1)+''.join(hcard_mv(c) for c in MV[:6])+m.group(2), rt, flags=re.S)
rt = re.sub(r'(<div class="reels mv">\n).*?(  </div><!--/reels-mv-->)', lambda m: m.group(1)+''.join(reel(v) for v in V if v['id'] in MVV)+m.group(2), rt, flags=re.S)
rz.write_text(rt, encoding='utf-8')

# /ritz 출장 지역 상자: 지역별 최근 사례 로테이션 + 7일 이내 NEW(브라우저에서 날짜로 판단)
RL = [('ulsan','울산'),('changwon','창원'),('gimhae','김해'),('yangsan','양산'),('busan','부산')]
PT = {'ulsan':(290,80),'yangsan':(225,120),'gimhae':(170,150),'changwon':(95,160),'masan':(120,195),'busan':(250,170)}
def short(c):
    a = c['area'].split(' · ')[0]
    a = re.sub(r'^(부산|울산|창원|김해|경남) ', '', a).strip() or c['area'].split(' · ')[-1]
    return a
lis = ''; mp = ''
for r, n in RL:
    cs = sorted([c for c in SL if region(c['area']) == r], key=lambda c: c.get('date',''), reverse=True)
    if not cs: continue
    its = ''.join(f'<span class="ri{" on" if i==0 else ""}" data-d="{c.get("date","")}"><em>{md(c.get("date",""))}</em><i class="nw">NEW</i>{e(short(c))} · {e(c["tag"])}</span>' for i, c in enumerate(cs[:5]))
    lis += f'\n      <li><a href="/clean/cases/?r={r}"><b>{n}</b><span class="rot">{its}</span><span class="rc">{len(cs)}곳</span></a></li>'
    top = cs[0]; key = 'masan' if r == 'changwon' and re.search('마산|진해', top['area']) else r
    x, y = PT[key]; dx = 26 if r == 'busan' else 13
    mp += (f'<g data-d="{top.get("date","")}"><circle cx="{x}" cy="{y}" r="{24 if r=="busan" else 16}"/>'
           f'<rect x="{x+dx}" y="{y-7}" width="30" height="14" rx="4"/><text x="{x+dx+15}" y="{y+3.5}" text-anchor="middle">NEW</text></g>')
rt = rz.read_text(encoding='utf-8')
rt = re.sub(r'(<ul class="reg-list">)<!--reglist-->.*?(</ul><!--/reglist-->)', lambda m: m.group(1)+'<!--reglist-->'+lis+'\n    '+m.group(2), rt, flags=re.S)
rt = re.sub(r'(<g class="mapnew">)<!--mapnew-->.*?(</g><!--/mapnew-->)', lambda m: m.group(1)+'<!--mapnew-->'+mp+m.group(2), rt, flags=re.S)
rz.write_text(rt, encoding='utf-8')
today = datetime.date.today().isoformat()
sm = R/'sitemap.xml'; x = sm.read_text(encoding='utf-8')
x = re.sub(r'(<loc>https://earningplace.kr/clean/cases/</loc><lastmod>)[^<]+', r'\g<1>'+today, x)
x = re.sub(r'(<loc>https://earningplace.kr/</loc><lastmod>)[^<]+', r'\g<1>'+today, x)
sm.write_text(x, encoding='utf-8')
print(f'built {len(cases)} cases')
