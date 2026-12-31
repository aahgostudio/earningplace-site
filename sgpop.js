/* 0101 숨고 우수활동 고수 선정 팝업 — 리츠클린 페이지(/clean)용
   끄려면: END 날짜를 지난 날로 바꾸거나 페이지에서 이 스크립트 줄을 빼면 됨 */
(function () {
  var END = '2027-01-31';
  var KEY = 'sgPopupHideUntil';
  var today = new Date().toISOString().slice(0, 10);
  if (today > END) return;
  try { if ((localStorage.getItem(KEY) || '') >= today) return; } catch (e) {}
  var css = '' +
    '.sgp-bg{position:fixed;inset:0;background:rgba(6,14,36,.55);z-index:9999;display:flex;align-items:center;justify-content:center;padding:24px;animation:sgpf .25s ease}' +
    '@keyframes sgpf{from{opacity:0}to{opacity:1}}' +
    '.sgp{width:100%;max-width:320px;background:#fff;border-radius:20px;padding:22px 20px 14px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.3);font-family:inherit}' +
    '.sgp-ic{width:52px;height:52px;margin:0 auto 10px;border-radius:18px;background:linear-gradient(135deg,#2E6BF6,#5B8CFF);display:grid;place-items:center}' +
    '.sgp small{display:inline-block;font-size:12px;font-weight:800;color:#2E6BF6;background:#EEF3FF;border-radius:99px;padding:3px 10px}' +
    '.sgp h3{margin:10px 0 6px;font-size:19px;font-weight:900;color:#0F172A;letter-spacing:-.3px;line-height:1.35}' +
    '.sgp p{margin:0 0 4px;font-size:14px;color:#475569}' +
    '.sgp .thx{font-size:13px;color:#64748B;margin:0 0 12px}' +
    '.sgp-rv{text-align:left;background:#F6F8FC;border-radius:12px;padding:10px 12px;margin:0 0 12px;display:flex;flex-direction:column;gap:7px}' +
    '.sgp-rv small{color:#94A3B8;font-size:11.5px;background:none;padding:0;border:0;font-weight:600;display:inline}.sgp-rv div{font-size:12.5px;line-height:1.45;color:#334155}.sgp-rv b{color:#2E6BF6;font-weight:800;margin-right:4px}' +
    '.sgp-go{display:flex;gap:8px;margin-bottom:10px}.sgp-go a{flex:1;text-decoration:none;border-radius:12px;padding:11px 0;font-size:14px;font-weight:800}' +
    '.sgp-call{background:#16347A;color:#fff}.sgp-sg{background:#EEF3FF;color:#2E6BF6}' +
    '.sgp-row{display:flex;gap:8px}.sgp-row button{flex:1;border:0;border-radius:12px;padding:9px 0;font:inherit;font-size:14px;font-weight:700;cursor:pointer}' +
    '.sgp-hide{background:#F1F5F9;color:#64748B}.sgp-ok{background:#F1F5F9;color:#334155}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var bg = document.createElement('div'); bg.className = 'sgp-bg';
  bg.innerHTML = '<div class="sgp" role="dialog" aria-label="숨고 우수활동 고수 선정">' +
    '<div class="sgp-ic"><svg viewBox="0 0 24 24" width="36" height="36"><path d="M12 2 21 8.5 12 22 3 8.5Z" fill="#fff"/><path d="M12 7.2l1.3 2.9 3.1.3-2.4 2 .8 3.1L12 13.9l-2.8 1.6.8-3.1-2.4-2 3.1-.3Z" fill="#2E6BF6"/></svg></div>' +
    '<small>◆ 숨고 우수활동 고수</small>' +
    '<h3>리츠종합클린이<br>숨고 우수활동 고수로 선정됐어요</h3>' +
    '<p>⭐ 5.0 · 후기 92개 · 고용 91회</p>' +
    '<p class="thx">믿고 맡겨주신 고객님들 덕분이에요. 감사합니다 🙏</p>' +
    '<div class="sgp-rv"><div><b>“</b>중간 중간 피드백과 사진, 하자까지 찾아주셨어요 <small>· 김** 입주청소</small></div>' +
    '<div><b>“</b>서랍과 모든 선반 탈착하여 꼼꼼히 해주시네요 <small>· 손** 리모델링 후 청소</small></div>' +
    '<div><b>“</b>시작 전과 완료 후 사진을 하나하나 올려주셨어요 <small>· 홍** 사무실 청소</small></div></div>' +
    '<div class="sgp-go"><a class="sgp-call" href="tel:01071932246">📞 무료 방문 견적</a><a class="sgp-sg" href="https://soomgo.com/profile/users/16351033" target="_blank" rel="noopener">숨고에서 보기</a></div>' +
    '<div class="sgp-row"><button class="sgp-hide" type="button">오늘 그만 보기</button><button class="sgp-ok" type="button">닫기</button></div></div>';
  function close(hide){ if (hide) { try { localStorage.setItem(KEY, today); } catch (e) {} } bg.remove(); }
  bg.addEventListener('click', function (e) { if (e.target === bg) close(false); });
  bg.querySelector('.sgp-hide').onclick = function () { close(true); };
  bg.querySelector('.sgp-ok').onclick = function () { close(false); };
  function show(){ document.body.appendChild(bg); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', show); else show();
})();
