#!/usr/bin/env python3
"""리츠부동산 매물 모음 /budongsan 생성 — budongsan/listings.json 기준.
매물 추가: listings.json에 항목 추가 + img/re/<매물번호>.jpg 넣고 이 스크립트 실행.
규칙(대표님 12/5): 매물노트 '진행' + 표시광고 명시 항목이 다 채워진 매물만. 계약완료 시 바로 뺀다."""
import json, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(R/'budongsan/listings.json', encoding='utf-8'))
CATS = [('apt','아파트'),('room','원룸·투룸'),('op','오피스텔'),('biz','상가·사무실')]
e = html.escape
tot = len(L)
gus = len({x['rows'][0][1].split()[1] for x in L if x['rows'] and len(x['rows'][0][1].split())>1})
now = sum(1 for x in L for a,b in x['rows'] if a=='입주' and '즉시' in b)
chips = f'<button class="on" data-f="all">전체 {tot}</button>' + ''.join(
    f'<button data-f="{c}">{n} {sum(1 for x in L if x["cat"]==c)}</button>' for c,n in CATS if any(x['cat']==c for x in L))
secs = ''
for c,n in CATS:
    items = [x for x in L if x['cat']==c]
    if not items: continue
    cards = ''.join(f'''<button class="c" data-no="{x['no']}"><div class="ph"><img src="/img/re/{x['no']}.jpg" alt="{e(x['title'])}" loading="lazy"><b>{x['k']}</b></div><div class="pr">{e(x['short'])}</div><div class="t">{e(x['name'])}</div><div class="s">{e(x['spec'])}</div></button>''' for x in items)
    secs += f'<section class="sec2" data-c="{c}"><div class="sh"><h2>{n} <i>{len(items)}</i></h2><a href="#" data-f="{c}">전체 →</a></div><div class="row">{cards}</div></section>'
data = {x['no']: {'k':x['k'],'price':x['price'],'title':x['title'],'rows':x['rows']} for x in L}
page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>매물 안내 | 리츠부동산</title>
<meta name="description" content="리츠부동산이 직접 보고 찍은 실매물. 부산 아파트·원룸·투룸·오피스텔·상가 매물 안내.">
<link rel="canonical" href="https://earningplace.kr/budongsan/">
<meta property="og:type" content="website"><meta property="og:site_name" content="리츠부동산">
<meta property="og:title" content="매물 안내 | 리츠부동산"><meta property="og:url" content="https://earningplace.kr/budongsan/">
<meta property="og:image" content="https://earningplace.kr/img/re/{L[0]['no'] if L else ''}.jpg">
<link rel="stylesheet" href="../site.css?v=1201e">
<style>
body{{background:var(--paper)}}
.top{{background:var(--re);color:#fff;padding:20px 0 26px}}.top .br{{display:flex;align-items:center;gap:8px;font-weight:800;font-size:15px;letter-spacing:.04em}}.top .br i{{width:28px;height:28px;border-radius:8px;background:#fff;color:var(--re);display:grid;place-items:center;font-style:normal}}
.top h1{{font-size:26px;line-height:1.35;margin:22px 0 6px}}.top p{{font-size:13.5px;opacity:.85}}
.st{{display:flex;gap:8px;margin-top:16px;max-width:520px}}.st div{{flex:1;background:rgba(255,255,255,.12);border-radius:12px;padding:10px;text-align:center;font-size:11.5px}}.st b{{display:block;font-size:19px;color:var(--gold)}}
.chips{{display:flex;gap:8px;padding:16px 0 4px;overflow:auto;scrollbar-width:none}}.chips button{{font:inherit;background:#fff;border:1px solid var(--line);padding:7px 13px;border-radius:99px;font-size:13px;font-weight:700;white-space:nowrap;color:var(--sub);cursor:pointer}}.chips button.on{{background:var(--re);color:#fff;border-color:var(--re)}}
.sec2{{padding:14px 0 6px}}.sh{{display:flex;justify-content:space-between;align-items:baseline}}.sh h2{{font-size:17px}}.sh i{{font-style:normal;color:var(--re)}}.sh a{{font-size:13px;color:var(--re);font-weight:700}}
.row{{display:flex;gap:10px;overflow:auto;padding:10px 0 6px;scrollbar-width:none}}.row::-webkit-scrollbar{{display:none}}
.c{{flex:0 0 46%;max-width:240px;font:inherit;text-align:left;cursor:pointer;background:#fff;border-radius:14px;overflow:hidden;border:1px solid var(--line);padding:0 0 10px;color:inherit}}.ph{{position:relative;aspect-ratio:1}}.ph img{{width:100%;height:100%;object-fit:cover}}.ph b{{position:absolute;left:8px;top:8px;background:var(--re);color:#fff;font-size:11px;padding:2px 7px;border-radius:5px}}
.pr{{font-size:16px;font-weight:800;color:var(--re);padding:8px 10px 0}}.t{{font-size:13px;font-weight:700;padding:1px 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.s{{font-size:11.5px;color:var(--sub);padding:0 10px}}
.filtered .row{{flex-wrap:wrap}}.filtered .c{{flex:0 0 calc(50% - 5px)}}@media(min-width:700px){{.filtered .c{{flex:0 0 calc(25% - 8px)}}}}
.blog{{margin:18px 0;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;justify-content:space-between;align-items:center;font-size:13.5px}}.blog b{{color:var(--re)}}
.office{{margin:6px 0 40px;font-size:11.5px;color:var(--sub);line-height:1.7}}
.mcall a{{background:var(--re)!important}}.mcall a.k{{background:#fff!important;color:var(--re)!important;flex:0 0 110px}}
.dim{{position:fixed;inset:0;background:rgba(20,10,40,.5);z-index:50;display:none;align-items:flex-end;justify-content:center}}.dim.on{{display:flex}}
.sheet{{background:#fff;width:100%;max-width:560px;max-height:88vh;overflow:auto;border-radius:20px 20px 0 0;padding:0 0 18px}}.sheet img{{width:100%;aspect-ratio:4/3;object-fit:cover}}
.sheet .in{{padding:14px 18px}}.sheet .p{{font-size:21px;font-weight:800;color:var(--re)}}.sheet h3{{font-size:15.5px;margin:2px 0 10px}}.sheet ul{{list-style:none;border-top:1px solid var(--line);font-size:13.5px}}.sheet li{{display:flex;gap:10px;padding:7px 0;border-bottom:1px dashed var(--line)}}.sheet li span{{min-width:70px;font-weight:700}}
.sheet .go{{display:block;margin:14px 18px 0;background:var(--re);color:#fff;text-align:center;padding:14px;border-radius:12px;font-weight:800}}.sheet .x{{position:sticky;top:0;float:right;margin:10px;background:#fff;border:0;border-radius:99px;width:34px;height:34px;font-size:18px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.15)}}
</style>
</head>
<body class="has-mcall">
<div class="top"><div class="wrap"><a class="br" href="/"><i>R</i>RITZ REAL ESTATE</a><h1>리츠부동산<br>직접 보고 찍은 매물</h1><p>실매물만 · 보증보험 2억 가입 · 수수료 카드 결제</p>
<div class="st"><div><b>{tot}</b>진행 매물</div><div><b>{gus}</b>지역</div><div><b>{now}</b>즉시 입주</div></div></div></div>
<div class="wrap" id="list">
<div class="chips">{chips}</div>
{secs}
<a class="blog" href="https://blog.naver.com/ritzbudongsan" target="_blank" rel="noopener"><span>📝 매물 이야기·동네 정보는 <b>블로그</b>에서</span><b>보러가기 →</b></a>
<div class="office"><b>리츠부동산공인중개사사무소</b> · 대표 공인중개사 권성환<br>등록번호 제26500-2026-00014호 · 부산광역시 수영구 연수로 367 · 010-7193-2246<br>※ 어닝플레이스와 별도 사업자로 운영됩니다. 매물은 계약 완료 시 바로 내립니다.</div>
</div>
<div class="mcall"><a href="tel:01071932246">📞 매물 문의</a><a class="k" href="https://blog.naver.com/ritzbudongsan">📝 블로그</a></div>
<div class="dim" id="dim"><div class="sheet" id="sheet"></div></div>
<script>
var D={json.dumps(data,ensure_ascii=False)};
function f(k){{var w=document.getElementById('list');w.classList.toggle('filtered',k!=='all');
document.querySelectorAll('.chips button').forEach(function(b){{b.classList.toggle('on',b.dataset.f===k)}});
document.querySelectorAll('.sec2').forEach(function(s){{s.style.display=(k==='all'||s.dataset.c===k)?'':'none'}});}}
document.querySelectorAll('[data-f]').forEach(function(b){{b.onclick=function(ev){{ev.preventDefault();f(b.dataset.f);window.scrollTo({{top:document.getElementById('list').offsetTop-10,behavior:'smooth'}})}}}});
function esc(s){{return String(s).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
document.querySelectorAll('.c').forEach(function(c){{c.onclick=function(){{var no=c.dataset.no,x=D[no];
var r=x.rows.map(function(a){{return'<li><span>'+esc(a[0])+'</span>'+esc(a[1])+'</li>'}}).join('');
document.getElementById('sheet').innerHTML='<button class="x" aria-label="닫기">×</button><img src="/img/re/'+no+'.jpg" alt=""><div class="in"><div class="p">'+esc(x.price)+'</div><h3>'+esc(x.title)+'</h3><ul>'+r+'<li><span>거래형태</span>'+esc(x.k)+'</li><li><span>매물번호</span>'+no+'</li></ul></div><a class="go" href="tel:01071932246">📞 이 매물 문의 ('+no+')</a>';
document.getElementById('dim').classList.add('on');document.querySelector('.sheet .x').onclick=cl;}}}});
function cl(){{document.getElementById('dim').classList.remove('on')}}
document.getElementById('dim').onclick=function(e){{if(e.target.id==='dim')cl()}};
</script>
</body></html>'''
open(R/'budongsan/index.html','w',encoding='utf-8').write(page)
print('built', tot, 'listings')
