/* 리츠 아카데미 창업반 1기 모집 팝업 — 회사 홈(첫 화면)용
   끄려면: 아래 END 날짜를 지난 날로 바꾸거나 페이지에서 이 스크립트 줄을 빼면 됨 */
(function () {
  var END = '2027-01-05';               // 모집 마감일 — 지나면 자동으로 안 뜸
  var KEY = 'academyPopupHideUntil';
  var today = new Date().toISOString().slice(0, 10);
  if (today > END) return;
  try { if ((localStorage.getItem(KEY) || '') >= today) return; } catch (e) {}

  var IMGS = ['card1', 'card5', 'card2', 'card4', 'card3'];
  var css = '' +
    '.ap-bg{position:fixed;inset:0;background:rgba(6,14,36,.72);z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px;animation:apf .25s ease}' +
    '@keyframes apf{from{opacity:0}to{opacity:1}}' +
    '.ap{width:100%;max-width:420px;background:#0f2556;border-radius:18px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.45);font-family:inherit}' +
    '.ap-track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}' +
    '.ap-track::-webkit-scrollbar{display:none}' +
    '.ap-track img{flex:0 0 100%;width:100%;aspect-ratio:4/5;object-fit:cover;scroll-snap-align:center;display:block}' +
    '.ap-dots{display:flex;gap:7px;justify-content:center;padding:10px 0 4px;background:#0f2556}' +
    '.ap-dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.3);transition:.2s}' +
    '.ap-dots i.on{background:#F68B1F;width:20px;border-radius:4px}' +
    '.ap-cta{display:flex;gap:8px;padding:10px 12px 12px;background:#0f2556}' +
    '.ap-cta a{flex:1;text-align:center;padding:12px 0;border-radius:10px;font-weight:800;font-size:15px;text-decoration:none}' +
    '.ap-cta .t{background:#F68B1F;color:#fff}.ap-cta .k{background:#FEE500;color:#191919}' +
    '.ap-foot{display:flex;justify-content:space-between;background:#fff;font-size:14px}' +
    '.ap-foot button{flex:1;padding:13px 0;border:0;background:none;color:#444;font:inherit;cursor:pointer}' +
    '.ap-foot button+button{border-left:1px solid #e5e7ee;font-weight:700;color:#16347A}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var base = '/img/academy/';
  var bg = document.createElement('div');
  bg.className = 'ap-bg';
  bg.innerHTML =
    '<div class="ap" role="dialog" aria-label="리츠 아카데미 창업반 1기 모집">' +
      '<div class="ap-track">' + IMGS.map(function (n, i) {
        return '<img src="' + base + n + '.jpg?v=1217b" alt="창업반 안내 ' + (i + 1) + '/' + IMGS.length + '"' + (i ? ' loading="lazy"' : '') + '>';
      }).join('') + '</div>' +
      '<div class="ap-dots">' + IMGS.map(function (_, i) { return '<i' + (i ? '' : ' class="on"') + '></i>'; }).join('') + '</div>' +
      '<div class="ap-cta"><a class="t" href="tel:01071932246">📞 상담 전화</a>' +
      '<a class="k" href="https://open.kakao.com/o/sYf6Guvi" target="_blank" rel="noopener">💬 카톡 상담</a></div>' +
      '<div class="ap-foot"><button data-a="day">오늘 하루 보지 않기</button><button data-a="close">닫기</button></div>' +
    '</div>';

  function close(hideToday) {
    if (hideToday) { try { localStorage.setItem(KEY, today); } catch (e) {} }
    bg.remove();
  }
  bg.addEventListener('click', function (e) {
    if (e.target === bg) return close(false);
    var a = e.target.getAttribute && e.target.getAttribute('data-a');
    if (a) close(a === 'day');
  });

  function show() {
    document.body.appendChild(bg);
    var tr = bg.querySelector('.ap-track'), dots = bg.querySelectorAll('.ap-dots i');
    tr.addEventListener('scroll', function () {
      var k = Math.round(tr.scrollLeft / tr.clientWidth);
      dots.forEach(function (d, i) { d.className = i === k ? 'on' : ''; });
    }, { passive: true });
    var idx = 0, timer = setInterval(function () {        // 3.5초마다 다음 장
      idx = (Math.round(tr.scrollLeft / tr.clientWidth) + 1) % IMGS.length;
      tr.scrollTo({ left: idx * tr.clientWidth, behavior: 'smooth' });
    }, 3500);
    tr.addEventListener('touchstart', function () { clearInterval(timer); }, { passive: true });
    tr.addEventListener('mousedown', function () { clearInterval(timer); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', show); else show();
})();
