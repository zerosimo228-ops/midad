/* مِداد — الطبقة الاجتماعية: XP، المستوى، الشارات، الخريطة، اللوحة */
(function () {
  'use strict';

  /* --- boot sequence --- */
  (function () {
    var boot = document.getElementById('boot');
    if (!boot) return;
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var seen = false;
    try { seen = sessionStorage.getItem('midad.boot') === '1'; } catch (e) {}
    if (reduce || seen) { boot.remove(); return; }
    var spans = boot.querySelectorAll('.log span');
    spans.forEach(function (s) { s.style.visibility = 'hidden'; });
    var i = 0;
    var timer = setInterval(function () {
      if (i < spans.length) { spans[i].style.visibility = 'visible'; i++; }
      else { clearInterval(timer); done(); }
    }, 130);
    function done() {
      try { sessionStorage.setItem('midad.boot', '1'); } catch (e) {}
      boot.classList.add('hide');
      setTimeout(function () { boot.remove(); }, 500);
    }
    setTimeout(done, 2600);
  })();

  var PKEY = 'midad.progress.v1', GKEY = 'midad.game.v1';
  var LEVELS = [
    { min: 0, name: 'مبتدئ' }, { min: 200, name: 'متعلّم' }, { min: 500, name: 'مبرمج مبتدئ' },
    { min: 900, name: 'مبرمج' }, { min: 1400, name: 'مهندس' }, { min: 2000, name: 'خبير' }, { min: 2800, name: 'أسطورة' }
  ];
  function read(k, def) {
    try { var d = JSON.parse(localStorage.getItem(k) || 'null'); return d && typeof d === 'object' ? d : def; } catch (e) { return def; }
  }
  var progress = read(PKEY, { done: {} });
  progress.done = progress.done || {};
  var game = read(GKEY, {});
  game.xp = game.xp || 0; game.badges = game.badges || {}; game.lessons = game.lessons || {};
  game.quiz = game.quiz || {}; game.challenges = game.challenges || {}; game.days = game.days || {};
  game.notes = game.notes || {}; game.bookmarks = game.bookmarks || []; game.name = game.name || '';
  function save() { try { localStorage.setItem(GKEY, JSON.stringify(game)); } catch (e) {} }

  var LESSONS = window.__LESSONS__ || {}, COURSES = window.__COURSES__ || [];
  function doneCount(c) { return c.lessons.filter(function (id) { return !!progress.done[id]; }).length; }
  function totalDone() { var n = 0; for (var k in progress.done) if (progress.done[k]) n++; return n; }
  function levelFor(xp) { var l = LEVELS[0], i = 0; LEVELS.forEach(function (L, idx) { if (xp >= L.min) { l = L; i = idx; } }); return { lvl: l, idx: i, next: LEVELS[i + 1] || null }; }
  function today() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function streak() {
    var n = 0, d = new Date();
    for (;;) {
      var k = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
      if (game.days[k]) { n++; d.setDate(d.getDate() - 1); } else break;
    }
    return n;
  }

  /* --- XP reconciliation: award for lessons completed elsewhere --- */
  var gained = 0;
  Object.keys(progress.done).forEach(function (id) {
    if (progress.done[id] && !game.lessons[id]) { game.lessons[id] = 1; gained += 50; }
  });
  if (gained) game.xp += gained;

  /* --- perfect quizzes on this page --- */
  var quiz = document.querySelector('.quiz');
  if (quiz) {
    var lid = quiz.getAttribute('data-lesson-id');
    var qs = quiz.querySelectorAll('.q');
    function checkQuiz() {
      if (!lid || game.quiz[lid]) return;
      var right = quiz.querySelectorAll('.q.right').length;
      if (qs.length && right === qs.length) { game.quiz[lid] = 1; game.xp += 30; save(); paintDash(); }
    }
    quiz.addEventListener('change', function () { setTimeout(checkQuiz, 60); });
    checkQuiz();
  }

  /* --- streak --- */
  var t = today();
  if (!game.days[t]) { game.days[t] = 1; }

  /* --- badges --- */
  var BADGES = [
    { id: 'first', ic: '01', name: 'البداية', desc: 'أكملت أول درس', test: function () { return totalDone() >= 1; } },
    { id: 'half', ic: '12', name: 'منتصف الطريق', desc: '12 درسًا مكتملًا', test: function () { return totalDone() >= 12; } },
    { id: 'html', ic: 'H', name: 'باني الواجهات', desc: 'أكملت HTML و CSS', test: function () { return courseDone('html-css'); } },
    { id: 'js', ic: 'JS', name: 'مشغّل المنطق', desc: 'أكملت JavaScript', test: function () { return courseDone('javascript'); } },
    { id: 'py', ic: 'Py', name: 'كاتب السكربتات', desc: 'أكملت Python', test: function () { return courseDone('python'); } },
    { id: 'perfect', ic: '100', name: 'دقيق', desc: 'خمسة اختبارات كاملة', test: function () { return Object.keys(game.quiz).length >= 5; } },
    { id: 'streak3', ic: '3d', name: 'منتظم', desc: '3 أيام متتالية', test: function () { return streak() >= 3; } },
    { id: 'all', ic: '24', name: 'المسار كامل', desc: 'كل الدروس الـ24', test: function () { return totalDone() >= 24; } },
    { id: 'xp500', ic: '500', name: 'نصف ألف', desc: '500 نقطة خبرة', test: function () { return game.xp >= 500; } }
  ];
  function courseDone(id) { var c = COURSES.filter(function (x) { return x.id === id; })[0]; return c && doneCount(c) === c.lessons.length; }
  BADGES.forEach(function (b) { try { if (!game.badges[b.id] && b.test()) { game.badges[b.id] = Date.now(); } } catch (e) {} });
  save();

  /* --- map --- */
  var mapRoot = document.getElementById('mapRoot');
  if (mapRoot) {
    var current = null;
    for (var ci = 0; ci < COURSES.length && !current; ci++) {
      for (var li = 0; li < COURSES[ci].lessons.length; li++) {
        if (!progress.done[COURSES[ci].lessons[li]]) { current = COURSES[ci].lessons[li]; break; }
      }
    }
    mapRoot.innerHTML = '<div class="map">' + COURSES.map(function (c, idx) {
      var d = doneCount(c);
      var nodes = c.lessons.map(function (id, i) {
        var m = LESSONS[id] || {};
        var isDone = !!progress.done[id];
        var isCur = id === current;
        var cls = isDone ? 'done' : (isCur ? 'current' : 'locked');
        return '<div class="node ' + cls + '"><span class="dot">' + (isDone ? '✓' : ('0' + (i + 1))) + '</span>' +
          '<span class="tx"><b>' + (m.title || id) + '</b><small>' + (isDone ? 'مكتمل' : isCur ? 'الدرس الحالي' : 'بانتظارك') + '</small></span>' +
          '<a href="' + (m.href || '#') + '" aria-label="' + (m.title || '') + '"></a></div>';
      }).join('');
      return '<div class="map-col"><h3>' + c.title + '<span class="chip">' + d + '/' + c.lessons.length + '</span></h3>' +
        '<div class="sub">stage ' + ('0' + (idx + 1)) + ' · ' + c.lessons.length + ' nodes</div><div class="nodes">' + nodes + '</div></div>';
    }).join('') + '</div>';
  }

  /* --- dashboard --- */
  var dashStats = document.getElementById('dashStats');
  if (dashStats) {
    var L = levelFor(game.xp);
    var nextMin = L.next ? L.next.min : L.lvl.min + 500;
    var pct = Math.min(100, Math.round(((game.xp - L.lvl.min) / Math.max(1, nextMin - L.lvl.min)) * 100));
    dashStats.innerHTML = [
      ['xp', game.xp, 'نقطة خبرة', 'lessons ×50 + quizzes ×30'],
      ['level', L.lvl.name, 'المستوى ' + (L.idx + 1), L.next ? ('التالي: ' + L.next.name) : 'أعلى مستوى'],
      ['streak', streak(), 'يوم متتالٍ', 'سلسلتك الحالية'],
      ['badges', Object.keys(game.badges).length + '/' + BADGES.length, 'شارة', 'تُفتح بشروط حقيقية']
    ].map(function (s) { return '<div class="stat"><div class="lbl">' + s[0] + '</div><div class="val">' + s[1] + '</div><div class="sub">' + s[2] + ' · ' + s[3] + '</div></div>'; }).join('');
    document.getElementById('dashLevel').innerHTML =
      '<div class="top"><b>' + L.lvl.name + '</b><span class="lvl">LVL ' + (L.idx + 1) + ' / ' + LEVELS.length + '</span>' +
      '<span class="xp">' + game.xp + ' XP' + (L.next ? (' — ' + (L.next.min - game.xp) + ' إلى ' + L.next.name) : '') + '</span></div>' +
      '<div class="bar"><i style="width:' + pct + '%"></i></div>';
    var dc = document.getElementById('dashCourses');
    dc.innerHTML = COURSES.map(function (c) {
      var d = doneCount(c), pc = Math.round(d / c.lessons.length * 100);
      var nextId = c.lessons.filter(function (id) { return !progress.done[id]; })[0];
      var nm = nextId && LESSONS[nextId] ? LESSONS[nextId].title : 'مكتملة';
      return '<div class="crow"><div class="nm">' + c.title + '<small>' + (nextId ? 'التالي: ' + nm : 'أكملت الدورة') + '</small></div>' +
        '<div class="bar"><i style="width:' + pc + '%"></i></div><div class="pc">' + d + '/' + c.lessons.length + '</div></div>';
    }).join('');
    document.getElementById('dashBadges').innerHTML = BADGES.map(function (b) {
      var on = !!game.badges[b.id];
      return '<div class="badge ' + (on ? 'on' : '') + '"><div class="ic">' + (on ? b.ic : '·') + '</div><b>' + b.name + '</b><small>' + b.desc + '</small></div>';
    }).join('');
    var notesEl = document.getElementById('dashNotes');
    var keys = Object.keys(game.notes).filter(function (k) { return (game.notes[k] || []).length; });
    if (!keys.length) notesEl.innerHTML = '<p style="color:var(--ink-3);font-size:13.5px">لا ملاحظات بعد. ستُضاف من صفحة الدرس.</p>';
    else notesEl.innerHTML = keys.map(function (k) {
      return '<div style="padding:10px 0;border-bottom:1px solid var(--line-2)"><a href="' + ((LESSONS[k] || {}).href || '#') + '" style="color:var(--neon);font-size:13px">' + ((LESSONS[k] || {}).title || k) + '</a>' +
        (game.notes[k] || []).map(function (n) { return '<p style="margin:6px 0 0;font-size:13px;color:var(--ink-2)">' + n.text + '</p>'; }).join('') + '</div>';
    }).join('');
    var nameInput = document.getElementById('certName');
    if (nameInput) { nameInput.value = game.name || ''; nameInput.addEventListener('input', function () { game.name = nameInput.value.trim(); save(); }); }
    document.getElementById('exportData').addEventListener('click', function () {
      var blob = new Blob([JSON.stringify({ progress: progress, game: game }, null, 2)], { type: 'application/json' });
      var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'midad-progress.json'; a.click();
    });
    document.getElementById('importData').addEventListener('change', function (e) {
      var f = e.target.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        try {
          var d = JSON.parse(r.result);
          if (d.progress) localStorage.setItem(PKEY, JSON.stringify(d.progress));
          if (d.game) localStorage.setItem(GKEY, JSON.stringify(d.game));
          location.reload();
        } catch (err) { alert('ملف غير صالح'); }
      };
      r.readAsText(f);
    });
    document.getElementById('resetData').addEventListener('click', function () {
      if (confirm('سيُحذف كل تقدّمك وملاحظاتك من هذا المتصفح. متأكد؟')) { localStorage.removeItem(PKEY); localStorage.removeItem(GKEY); location.href = 'index.html'; }
    });
  }

  /* --- challenges --- */
  document.querySelectorAll('[data-task-done]').forEach(function (btn) {
    var id = 'c' + btn.getAttribute('data-task-done');
    if (game.challenges[id]) { btn.textContent = 'منجز ✓'; btn.disabled = true; btn.style.opacity = .6; }
    btn.addEventListener('click', function () {
      if (game.challenges[id]) return;
      game.challenges[id] = Date.now();
      game.xp += parseInt(btn.closest('.task').querySelector('.xp-tag').textContent.replace(/\D/g, ''), 10) || 40;
      save(); btn.textContent = 'منجز ✓'; btn.disabled = true; btn.style.opacity = .6;
      var n = document.createElement('div'); n.className = 'toast show'; n.textContent = 'تم — أُضيفت النقاط'; document.body.appendChild(n);
      setTimeout(function () { n.remove(); }, 1600);
    });
  });

  /* --- certificate --- */
  var certName = document.getElementById('certNameOut');
  if (certName) {
    var L2 = levelFor(game.xp);
    certName.textContent = game.name || 'اكتب اسمك في لوحة التقدّم';
    document.getElementById('certLevel').textContent = L2.lvl.name;
    document.getElementById('certXp').textContent = game.xp;
    document.getElementById('certDate').textContent = new Date().toLocaleDateString('ar-EG', { year: 'numeric', month: 'long', day: 'numeric' });
    var bodyEl = document.getElementById('certBody');
    var d = totalDone();
    bodyEl.textContent = d >= 24 ? 'أكمل مسار تعلّم البرمجة كاملًا: HTML و CSS، ثم JavaScript، ثم Python — 24 درسًا واختباراتها.'
      : 'أكمل ' + d + ' من 24 درسًا في مسار تعلّم البرمجة على منصة مِداد.';
  }

  function paintDash() {
    try {
      var stats = document.getElementById('dashStats');
      if (!stats) return;
      var L = levelFor(game.xp), nextMin = L.next ? L.next.min : L.lvl.min + 500;
      var pct = Math.min(100, Math.round(((game.xp - L.lvl.min) / Math.max(1, nextMin - L.lvl.min)) * 100));
      var vals = stats.querySelectorAll('.stat .val');
      if (vals[0]) vals[0].textContent = game.xp;
      if (vals[1]) vals[1].textContent = L.lvl.name;
      if (vals[3]) vals[3].textContent = Object.keys(game.badges).length + '/' + BADGES.length;
      var lv = document.getElementById('dashLevel');
      if (lv) {
        lv.innerHTML = '<div class="top"><b>' + L.lvl.name + '</b><span class="lvl">LVL ' + (L.idx + 1) + ' / ' + LEVELS.length + '</span>' +
          '<span class="xp">' + game.xp + ' XP' + (L.next ? (' — ' + (L.next.min - game.xp) + ' إلى ' + L.next.name) : '') + '</span></div>' +
          '<div class="bar"><i style="width:' + pct + '%"></i></div>';
      }
    } catch (e) {}
  }
  window.Midad = { game: game, save: save, levelFor: levelFor, streak: streak, badges: BADGES, progress: progress, paintDash: paintDash };
})();
