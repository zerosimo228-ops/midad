/* مِداد — التقدّم، النسخ، الاختبارات، الوضع الليلي */
(function () {
  'use strict';

  var KEY = 'midad.progress.v1';

  function readStore() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return { v: 1, done: {}, last: null, theme: null };
      var d = JSON.parse(raw);
      if (!d || typeof d !== 'object') throw 0;
      d.done = d.done || {}; d.v = 1;
      return d;
    } catch (e) { return { v: 1, done: {}, last: null, theme: null }; }
  }
  function writeStore(s) {
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {}
  }
  var store = readStore();
  function save() { writeStore(store); }

  /* ---------- theme ---------- */
  var root = document.documentElement;
  function applyTheme(t) {
    root.setAttribute('data-theme', t);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', t === 'dark' ? '#0A0E13' : '#F6F5F1');
  }
  var btn = document.getElementById('themeToggle');
  if (btn) {
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      store.theme = next; save(); applyTheme(next);
    });
  }
  if (store.theme) applyTheme(store.theme);

  /* ---------- progress ---------- */
  function totalFor(course) {
    var el = document.querySelector('[data-course="' + course + '"]');
    if (!el) return 0;
    return parseInt(el.getAttribute('data-total') || '0', 10);
  }
  function doneFor(course) {
    var n = 0, t = totalFor(course);
    for (var i = 1; i <= t; i++) {
      if (store.done[course + '-' + pad(i)]) n++;
    }
    return n;
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }


  function pickContinue() {
    var courses = window.__COURSES__ || [];
    var map = window.__LESSONS__ || {};
    var last = store.last;
    var startCourse = 0;
    if (last) {
      for (var i = 0; i < courses.length; i++) {
        if (courses[i].lessons.indexOf(last) > -1) { startCourse = i; break; }
      }
      if (!store.done[last] && map[last]) {
        return { id: last, title: map[last].title, href: map[last].href, course: courses[startCourse] ? courses[startCourse].title : '', courseId: courses[startCourse] ? courses[startCourse].id : '' };
      }
    }
    for (var c = startCourse; c < courses.length; c++) {
      for (var j = 0; j < courses[c].lessons.length; j++) {
        var lid = courses[c].lessons[j];
        if (!store.done[lid] && map[lid]) {
          return { id: lid, title: map[lid].title, href: map[lid].href, course: courses[c].title, courseId: courses[c].id };
        }
      }
    }
    if (map['html-css-01']) return { id: 'html-css-01', title: 'أكملت كل الدروس — للمراجعة', href: map['html-css-01'].href, course: courses[0] ? courses[0].title : '', courseId: courses[0] ? courses[0].id : '' };
    return null;
  }

  function paint() {
    /* sidebar + rows */
    document.querySelectorAll('[data-lesson]').forEach(function (a) {
      var id = a.getAttribute('data-lesson');
      var isDone = !!store.done[id];
      a.classList.toggle('is-done', isDone);
      var n = a.querySelector('.n');
      if (n && isDone && !n.querySelector('svg')) {
        n.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>';
      }
      if (a.classList.contains('is-current') && n && !isDone) {
        /* keep number */
      }
    });

    /* per-course progress bars */
    document.querySelectorAll('[data-progress]').forEach(function (bar) {
      var course = bar.getAttribute('data-progress');
      var t = totalFor(course), d = doneFor(course);
      var pct = t ? Math.round((d / t) * 100) : 0;
      var fill = bar.querySelector('i');
      if (fill) fill.style.width = pct + '%';
      var label = bar.parentElement && bar.parentElement.querySelector('[data-count]');
      if (label) label.textContent = d + ' من ' + t;
      var ring = bar.parentElement && bar.parentElement.querySelector('.ring');
      if (ring) { ring.style.setProperty('--p', pct); var s = ring.querySelector('span'); if (s) s.textContent = pct + '%'; }
    });

    /* course cards on the landing page */
    document.querySelectorAll('[data-card-course]').forEach(function (card) {
      var course = card.getAttribute('data-card-course');
      var t = totalFor(course), d = doneFor(course);
      var badge = card.querySelector('[data-card-state]');
      if (badge && t) {
        if (d === 0) { badge.textContent = 'لم تبدأ بعد'; }
        else if (d >= t) { badge.textContent = 'مكتملة ✓'; badge.className = 'chip good'; }
        else { badge.textContent = d + ' من ' + t; badge.className = 'chip soft'; }
      }
    });

    /* continue card */
    var cont = document.getElementById('continueCard');
    if (cont) {
      var started = Object.keys(store.done).length > 0 || !!store.last;
      var sec = cont.closest('section');
      if (started) { if (sec) sec.style.display = ''; cont.style.display = ''; }
      else if (sec) { sec.style.display = 'none'; }
      var target = pickContinue();
      var a = cont.querySelector('a');
      var ttl = cont.querySelector('[data-continue-title]');
      var sub = cont.querySelector('[data-continue-sub]');
      if (a && target) {
        a.setAttribute('href', target.href);
        if (ttl) ttl.textContent = target.title || 'الدرس الأول';
        if (sub && target.course) sub.textContent = target.course + ' — تقدّمك محفوظ في هذا المتصفح.';
        var ring = cont.querySelector('.ring');
        if (ring && target.course) {
          var t = totalFor(target.courseId), d = doneFor(target.courseId);
          var pct = t ? Math.round((d / t) * 100) : 0;
          ring.style.setProperty('--p', pct);
          var rspan = ring.querySelector('span');
          if (rspan) rspan.textContent = pct + '%';
        }
      }
    }
  }

  /* ---------- copy buttons ---------- */
  function toast(msg) {
    var t = document.getElementById('toast');
    if (!t) { t = document.createElement('div'); t.id = 'toast'; t.className = 'toast'; document.body.appendChild(t); }
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { t.classList.remove('show'); }, 1800);
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('.copy') : null;
    if (!b) return;
    var block = b.closest('.codeblock');
    var code = block && block.querySelector('code');
    if (!code) return;
    var text = code.innerText.replace(/\u00a0/g, ' ');
    var done = function () {
      b.classList.add('done');
      b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg> تم النسخ';
      toast('تم نسخ الكود');
      setTimeout(function () {
        b.classList.remove('done');
        b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg> نسخ';
      }, 2000);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { legacyCopy(text, done); });
    } else { legacyCopy(text, done); }
  });
  function legacyCopy(text, cb) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:-1000px;opacity:0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); cb(); } catch (e) { toast('انسخ الكود يدويًا'); }
    document.body.removeChild(ta);
  }

  /* ---------- quiz ---------- */
  document.querySelectorAll('.quiz').forEach(function (quiz) {
    var qs = quiz.querySelectorAll('.q');
    var scoreEl = quiz.querySelector('[data-score]');
    var retry = quiz.querySelector('[data-retry]');
    var lessonId = quiz.getAttribute('data-lesson-id');

    function evaluate() {
      var answered = 0, right = 0;
      qs.forEach(function (q) {
        var picked = q.querySelector('input:checked');
        if (!picked) return;
        answered++;
        var correct = parseInt(q.getAttribute('data-correct'), 10);
        var idx = Array.prototype.indexOf.call(q.querySelectorAll('input'), picked);
        var ok = idx === correct;
        if (ok) right++;
        q.classList.add('answered');
        q.classList.toggle('right', ok);
        q.classList.toggle('wrong', !ok);
        var fb = q.querySelector('.fb');
        if (fb) fb.textContent = (ok ? '✓ صحيح. ' : '✗ ليس صحيحًا. ') + (q.getAttribute('data-explain') || '');
      });
      if (scoreEl) scoreEl.textContent = answered ? ('نتيجتك: ' + right + ' من ' + qs.length) : '';
      if (answered === qs.length) {
        if (right === qs.length) {
          completeLesson(lessonId, true);
          if (scoreEl) scoreEl.textContent = 'نتيجتك: ' + right + ' من ' + qs.length + ' — أكملت الدرس ✓';
        } else if (retry) {
          retry.style.display = '';
        }
      }
    }
    quiz.addEventListener('change', function (e) {
      var lab = e.target.closest('label');
      if (lab) {
        var siblings = lab.parentElement.querySelectorAll('label');
        siblings.forEach(function (s) { s.classList.toggle('picked', s === lab); });
      }
      /* one attempt per question: lock after first pick */
      var q = e.target.closest('.q');
      if (q) {
        q.classList.add('answered');
        var correct = parseInt(q.getAttribute('data-correct'), 10);
        var idx = Array.prototype.indexOf.call(q.querySelectorAll('input'), e.target);
        var ok = idx === correct;
        q.classList.toggle('right', ok);
        q.classList.toggle('wrong', !ok);
        var fb = q.querySelector('.fb');
        if (fb) fb.textContent = (ok ? '✓ صحيح. ' : '✗ ليس صحيحًا. ') + (q.getAttribute('data-explain') || '');
        updateScore();
      }
    });
    function updateScore() {
      var answered = 0, right = 0;
      qs.forEach(function (q) {
        if (!q.classList.contains('answered')) return;
        answered++;
        if (q.classList.contains('right')) right++;
      });
      if (scoreEl) scoreEl.textContent = 'نتيجتك: ' + right + ' من ' + qs.length;
      if (answered === qs.length) {
        if (right === qs.length) {
          completeLesson(lessonId, true);
          if (scoreEl) scoreEl.textContent = 'نتيجتك: ' + right + ' من ' + qs.length + ' — أكملت الدرس ✓';
        } else if (retry) { retry.style.display = ''; }
      }
    }
    if (retry) retry.addEventListener('click', function () {
      qs.forEach(function (q) {
        q.classList.remove('answered', 'right', 'wrong');
        q.querySelectorAll('label').forEach(function (l) { l.classList.remove('picked'); });
        q.querySelectorAll('input').forEach(function (i) { i.checked = false; });
      });
      if (scoreEl) scoreEl.textContent = '';
      retry.style.display = 'none';
    });
  });

  /* ---------- lesson page bookkeeping ---------- */
  var lessonEl = document.querySelector('[data-current-lesson]');
  if (lessonEl) {
    var id = lessonEl.getAttribute('data-current-lesson');
    store.last = id;
    var href = location.pathname.split('/').slice(-3).join('/');
    store.href = store.href || {};
    store.href[id] = href;
    save();
    var markBtn = document.getElementById('markDone');
    if (markBtn) markBtn.addEventListener('click', function () {
      completeLesson(id, true);
      toast('تم حفظ تقدّمك');
    });
  }

  function completeLesson(id, goNext) {
    if (!id) return;
    if (!store.done[id]) { store.done[id] = Date.now(); save(); }
    document.body.classList.add('is-complete');
    paint();
    var nx = document.getElementById('nextLink');
    if (goNext && nx) {
      var bar = document.querySelector('.lesson-foot');
      if (bar) bar.classList.add('is-complete');
    }
  }

  /* ---------- mobile sidebar ---------- */
  var st = document.querySelector('.side-toggle');
  if (st) st.addEventListener('click', function () {
    var card = st.closest('.side-card');
    card.classList.toggle('open');
    st.setAttribute('aria-expanded', card.classList.contains('open') ? 'true' : 'false');
  });

  paint();
  window.MidadProgress = { store: store, save: save, paint: paint, complete: completeLesson };
})();
