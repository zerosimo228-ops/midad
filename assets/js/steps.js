/* مِداد — محرّك التمارين التفاعلية داخل الدروس */
(function () {
  'use strict';
  var holder = document.getElementById('stepData');
  if (!holder) return;
  var LID = holder.getAttribute('data-lesson');
  var STEPS;
  try { STEPS = JSON.parse(holder.textContent || '[]'); } catch (e) { return; }
  if (!STEPS.length) return;

  var GKEY = 'midad.game.v1', PKEY = 'midad.progress.v1';
  var M = window.Midad;
  var g = M ? M.game : (function () { try { return JSON.parse(localStorage.getItem(GKEY) || '{}'); } catch (e) { return {}; } })();
  g.steps = g.steps || {};
  var st = g.steps[LID] = g.steps[LID] || {};

  function save() { try { if (M) { M.save(); } else { localStorage.setItem(GKEY, JSON.stringify(g)); } } catch (e) {} }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function norm(s) {
    return String(s == null ? '' : s).replace(/\u00a0/g, ' ').trim().replace(/\s+/g, ' ').toLowerCase();
  }
  function doneCount() { var n = 0; for (var k in st) if (st[k]) n++; return n; }

  function counter() {
    var el = document.querySelector('[data-step-count]');
    if (el) el.textContent = doneCount() + ' من ' + STEPS.length + ' تمارين';
  }

  function award(i, step) {
    if (st[i]) return 0;
    st[i] = 1;
    var xp = step.xp || 15;
    g.xp = (g.xp || 0) + xp;
    save();
    counter();
    if (typeof paintGate === 'function') paintGate();
    return xp;
  }

  function maybeComplete() {
    if (doneCount() < STEPS.length) return;
    var p;
    try { p = JSON.parse(localStorage.getItem(PKEY) || '{}'); } catch (e) { p = {}; }
    p.done = p.done || {};
    if (!p.done[LID]) {
      var btn = document.getElementById('markDone');
      if (btn) { btn.click(); } else { p.done[LID] = Date.now(); localStorage.setItem(PKEY, JSON.stringify(p)); }
    }
    var foot = document.querySelector('.lesson-foot');
    if (foot) foot.classList.add('is-complete');
    var banner = document.getElementById('stepsDone');
    if (banner) { banner.hidden = false; }
  }

  function fb(box, cls, html) {
    box.className = 'step-fb ' + cls;
    box.innerHTML = html;
    box.hidden = false;
  }

  function render(step, i, host) {
    var body = host.querySelector('.step-body');
    var fbox = host.querySelector('.step-fb');

    if (step.t === 'mcq') {
      var h = '<div class="opt-list">';
      step.o.forEach(function (o, k) {
        h += '<button type="button" class="opt" data-k="' + k + '"><span class="k">' + (k + 1) + '</span><span>' + esc(o) + '</span></button>';
      });
      body.innerHTML = h + '</div>';
      body.querySelectorAll('.opt').forEach(function (b) {
        b.addEventListener('click', function () {
          var k = +b.getAttribute('data-k');
          if (k === step.a) {
            body.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; });
            b.classList.add('is-right');
            var xp = award(i, step);
            fb(fbox, 'ok', '✓ صحيح. ' + esc(step.why) + (xp ? ' <b>+' + xp + ' XP</b>' : ''));
            maybeComplete();
          } else {
            b.classList.add('is-wrong');
            var why = (step.wrong && step.wrong[k]) ? step.wrong[k] : 'ليست الإجابة الصحيحة. أعد قراءة الشرح أعلى التمرين ثم جرّب مرة أخرى.';
            fb(fbox, 'no', '✗ ' + esc(why) + ' <span class="again">جرّب مرة أخرى</span>');
          }
        });
      });
      return;
    }

    if (step.t === 'blank') {
      var code = esc(step.code).replace(/___/g, '<input class="blank-in" type="text" autocomplete="off" spellcheck="false" aria-label="اكتب الإجابة">');
      body.innerHTML = '<div class="blank-code" dir="ltr">' + code + '</div>' +
        '<div class="step-actions"><button type="button" class="btn btn-primary btn-sm" data-check>افحص</button>' +
        (step.hint ? '<button type="button" class="btn btn-ghost btn-sm" data-hint>تلميح</button>' : '') + '</div>';
      var inputs = body.querySelectorAll('.blank-in');
      if (inputs[0]) inputs[0].focus();
      body.querySelector('[data-check]').addEventListener('click', function () {
        var vals = Array.prototype.map.call(inputs, function (x) { return norm(x.value); });
        var want = step.a.length === 1 && vals.length > 1 ? vals.map(function () { return norm(step.a[0]); }) : step.a.map(norm);
        var ok = vals.length === want.length && vals.every(function (v, k) { return v === want[k]; });
        if (ok) {
          inputs.forEach(function (x) { x.disabled = true; });
          var xp = award(i, step);
          fb(fbox, 'ok', '✓ صحيح. ' + esc(step.why) + (xp ? ' <b>+' + xp + ' XP</b>' : ''));
          maybeComplete();
        } else {
          fb(fbox, 'no', '✗ ليس بعد. تحقق من الإملاء والحروف: المطلوب كلمة واحدة في الفراغ. <span class="again">عدّل وجرّب</span>');
        }
      });
      var hb = body.querySelector('[data-hint]');
      if (hb) hb.addEventListener('click', function () { fb(fbox, 'hint', 'تلميح: ' + esc(step.hint)); });
      return;
    }

    if (step.t === 'order') {
      var idx = step.lines.map(function (_, k) { return k; });
      // خلط ثابت لكل درس/خطوة حتى لا يتغير عند كل تحميل
      var seed = i * 7919 + LID.length * 31;
      for (var q = idx.length - 1; q > 0; q--) {
        seed = (seed * 1103515245 + 12345) & 0x7fffffff;
        var r = seed % (q + 1);
        var tmp = idx[q]; idx[q] = idx[r]; idx[r] = tmp;
      }
      var picked = [];
      function paint() {
        var h = '<div class="ord-wrap"><div class="ord-pool">';
        idx.forEach(function (k) {
          if (picked.indexOf(k) >= 0) return;
          h += '<button type="button" class="ord-line" data-k="' + k + '" dir="ltr">' + esc(step.lines[k]) + '</button>';
        });
        h += '</div><ol class="ord-picked">';
        picked.forEach(function (k, pos) {
          h += '<li data-k="' + k + '"><span dir="ltr">' + esc(step.lines[k]) + '</span><button type="button" class="ord-x" aria-label="إزالة">×</button></li>';
        });
        h += '</ol></div><div class="step-actions"><button type="button" class="btn btn-primary btn-sm" data-check' + (picked.length < step.lines.length ? ' disabled' : '') + '>افحص الترتيب</button><button type="button" class="btn btn-ghost btn-sm" data-reset>إعادة</button></div>';
        body.innerHTML = h;
        body.querySelectorAll('.ord-line').forEach(function (b) {
          b.addEventListener('click', function () { picked.push(+b.getAttribute('data-k')); paint(); });
        });
        body.querySelectorAll('.ord-x').forEach(function (b) {
          b.addEventListener('click', function () {
            var k = +b.closest('li').getAttribute('data-k');
            picked = picked.filter(function (x) { return x !== k; });
            paint();
          });
        });
        body.querySelector('[data-reset]').addEventListener('click', function () { picked = []; paint(); });
        body.querySelector('[data-check]').addEventListener('click', function () {
          var ok = picked.every(function (k, pos) { return k === pos; });
          if (ok) {
            body.querySelectorAll('button').forEach(function (x) { x.disabled = true; });
            var xp = award(i, step);
            fb(fbox, 'ok', '✓ ترتيب صحيح. ' + esc(step.why) + (xp ? ' <b>+' + xp + ' XP</b>' : ''));
            maybeComplete();
          } else {
            var firstBad = picked.findIndex(function (k, pos) { return k !== pos; });
            fb(fbox, 'no', '✗ السطر رقم ' + (firstBad + 1) + ' في ترتيبك ليس في مكانه. ' + esc(step.why || '') + ' <span class="again">أعد الترتيب</span>');
          }
        });
      }
      paint();
      return;
    }

    if (step.t === 'run') {
      var kind = step.expect.kind;
      body.innerHTML = '<div class="run-grid"><div class="run-edit">' +
        '<textarea spellcheck="false" dir="ltr" aria-label="محرّر الكود">' + esc(step.starter || '') + '</textarea>' +
        '<div class="step-actions"><button type="button" class="btn btn-primary btn-sm" data-run>▶ تشغيل</button>' +
        (step.hint ? '<button type="button" class="btn btn-ghost btn-sm" data-hint>تلميح</button>' : '') +
        '</div></div><div class="run-out"><div class="run-out-head"><span>' +
        (kind === 'html' ? 'النتيجة المرئية' : kind === 'js' ? 'console' : 'فحص الكود') +
        '</span></div><div class="run-preview" data-prev></div><pre class="run-log" data-log></pre></div></div>';
      var ta = body.querySelector('textarea'), prev = body.querySelector('[data-prev]'), log = body.querySelector('[data-log]');
      var runBtn = body.querySelector('[data-run]');
      var solved = !!st[i];
      if (solved) { ta.disabled = true; runBtn.disabled = true; }

      function out(html) { log.innerHTML = html; }
      function pass() {
        var xp = award(i, step);
        fb(fbox, 'ok', '✓ نجح. ' + esc(step.why) + (xp ? ' <b>+' + xp + ' XP</b>' : ''));
        ta.disabled = true; runBtn.disabled = true;
        maybeComplete();
      }
      function fail(msg) { fb(fbox, 'no', '✗ ' + msg + ' <span class="again">عدّل الكود وجرّب</span>'); }

      runBtn.addEventListener('click', function () {
        var code = ta.value;
        if (kind === 'js') {
          var lines = [];
          var con = { log: function () { lines.push(Array.prototype.slice.call(arguments).map(function (a) { return typeof a === 'object' ? JSON.stringify(a) : String(a); }).join(' ')); } };
          var err = null;
          try { new Function('console', code)(con); } catch (e) { err = String(e && e.message || e); }
          out(err ? '<span class="err">' + esc(err) + '</span>' : lines.map(function (l) { return esc(l); }).join('\n') || '<span class="dim">لا مخرجات. استخدم console.log لطباعة شيء.</span>');
          if (err) return fail('الكود توقف بخطأ: ' + esc(err));
          var want = norm(step.expect.out);
          var got = norm(lines[lines.length - 1] || '');
          if (got === want) pass();
          else fail('الناتج ليس المطلوب. المتوقع: <code dir="ltr">' + esc(step.expect.out) + '</code> — والظاهر: <code dir="ltr">' + esc(lines[lines.length - 1] || 'لا شيء') + '</code>');
          return;
        }
        if (kind === 'html') {
          prev.innerHTML = '';
          var sr = prev.attachShadow ? prev.attachShadow({ mode: 'open' }) : prev;
          sr.innerHTML = '<style>body{font-family:system-ui,sans-serif;color:#111;margin:0;padding:8px;line-height:1.6}h1,h2,h3{margin:.4em 0}</style>' + code;
          out('<span class="dim">تم الرسم. يُفحص وجود العناصر المطلوبة.</span>');
          var ok = true, missing = [];
          [step.expect.sel, step.expect.also].filter(Boolean).forEach(function (sel) {
            var el = null;
            try { el = sr.querySelector(sel); } catch (e) {}
            if (!el) { ok = false; missing.push(sel); }
          });
          if (step.expect.text) {
            var t = (sr.textContent || '');
            if (t.indexOf(step.expect.text) < 0) { ok = false; missing.push('النص «' + step.expect.text + '»'); }
          }
          if (ok) pass();
          else fail('الصفحة لا تحتوي: <code dir="ltr">' + esc(missing.join(' — ')) + '</code>');
          return;
        }
        // py: فحص شكلي معلن
        var src = code;
        var need = step.expect.need || [], forbid = step.expect.forbid || [];
        var miss = need.filter(function (pat) { return !(new RegExp(pat, 'm')).test(src); });
        var bad = forbid.filter(function (pat) { return (new RegExp(pat, 'm')).test(src); });
        out('<span class="dim">فحص شكلي (Python لا يُنفَّذ في المتصفح): ' + esc(need.join(' , ')) + '</span>');
        if (!miss.length && !bad.length) pass();
        else fail((miss.length ? 'ينقص الكود: <code dir="ltr">' + esc(miss.join(' , ')) + '</code>. ' : '') + (bad.length ? 'يجب ألا يحتوي: <code dir="ltr">' + esc(bad.join(' , ')) + '</code>.' : ''));
      });
      var hb2 = body.querySelector('[data-hint]');
      if (hb2) hb2.addEventListener('click', function () { fb(fbox, 'hint', 'تلميح: ' + esc(step.hint)); });
      if (solved) fb(fbox, 'ok', '✓ هذا التمرين محلول عندك.');
      return;
    }
  }

  var GATED = holder.getAttribute('data-gate') === '1';

  function lockedFrom() {
    if (!GATED) return -1;
    for (var k = 0; k < STEPS.length; k++) { if (!st[k]) return k; }
    return STEPS.length;
  }

  function paintGate() {
    var lim = lockedFrom();
    Array.prototype.forEach.call(document.querySelectorAll('.step[data-i]'), function (host) {
      var i = +host.getAttribute('data-i');
      var locked = lim >= 0 && i > lim;
      host.classList.toggle('is-locked', locked);
      var body = host.querySelector('.step-body');
      if (body) body.hidden = locked;
      var note = host.querySelector('.step-lock');
      if (locked && !note) {
        note = document.createElement('div');
        note.className = 'step-lock';
        note.textContent = '🔒 يُفتح بعد إتمام الخطوة السابقة';
        host.appendChild(note);
      } else if (!locked && note) {
        note.parentNode.removeChild(note);
      }
    });
  }

  var hosts = document.querySelectorAll('.step[data-i]');
  Array.prototype.forEach.call(hosts, function (host) {
    var i = +host.getAttribute('data-i');
    var step = STEPS[i];
    if (!step) return;
    if (st[i]) host.classList.add('is-done');
    render(step, i, host);
  });
  paintGate();
  var origMaybe = maybeComplete;

  counter();
  var markBtn = document.getElementById('markDone');
  if (markBtn && doneCount() < STEPS.length) {
    markBtn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopImmediatePropagation();
      var left = STEPS.length - doneCount();
      var hintEl = document.getElementById('stepNeed');
      if (!hintEl) {
        hintEl = document.createElement('div');
        hintEl.id = 'stepNeed';
        hintEl.className = 'step-need';
        markBtn.parentNode.insertBefore(hintEl, markBtn.nextSibling);
      }
      hintEl.textContent = 'الدرس يُكتمل تلقائيًا بعد إتمام تمارينه. بقي ' + left + ' من ' + STEPS.length + '.';
    }, true);
  }
  if (doneCount() >= STEPS.length) maybeComplete();
})();
