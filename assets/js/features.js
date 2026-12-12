/* مِداد — لوحة الأوامر، البحث، الطرفية، المختبر، الملاحظات */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var game = (window.Midad && window.Midad.game) || null;
  function saveGame() { if (window.Midad) window.Midad.save(); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

  /* ============ PALETTE + SEARCH ============ */
  var PAGES = [
    ['لوحة التقدّم', 'dashboard.html', 'xp، مستوى، شارات'],
    ['خريطة التعلّم', 'map.html', 'كل الدروس كعقد'],
    ['الدورات', 'index.html#courses', 'ثلاث دورات'],
    ['تمارين ومسائل', 'challenges.html', 'تمارين مُقيَّمة'],
    ['مشاريع', 'projects.html', 'ثلاثة مشاريع'],
    ['المختبر', 'playground.html', 'HTML/CSS/JS'],
    ['الطرفية', 'terminal.html', 'أوامر'],
    ['المصطلحات', 'glossary.html', '24 مصطلحًا'],
    ['أسئلة المقابلات', 'interview.html', '15 سؤالًا'],
    ['شهادة إتمام', 'certificate.html', 'طباعة']
  ];
  var index = null, paletteEl = $('#palette'), pInput = $('#paletteInput'), pList = $('#paletteList');
  var active = 0, results = [];

  function baseItems() {
    var items = [];
    (window.__COURSES__ || []).forEach(function (c) {
      c.lessons.forEach(function (id, i) {
        var m = (window.__LESSONS__ || {})[id];
        if (m) items.push({ title: m.title, sub: c.title + ' · درس ' + (i + 1), href: m.href, type: 'lesson' });
      });
    });
    PAGES.forEach(function (p) { items.push({ title: p[0], sub: p[2], href: p[1], type: 'page' }); });
    items.push({ title: 'تبديل الوضع الليلي', sub: 'action', action: 'theme', type: 'action' });
    items.push({ title: 'تصدير تقدّمي', sub: 'action', action: 'export', type: 'action' });
    return items;
  }
  function openPalette() {
    if (!paletteEl) return;
    paletteEl.hidden = false;
    pInput.value = ''; renderPalette('');
    setTimeout(function () { pInput.focus(); }, 20);
  }
  function closePalette() { if (paletteEl) { paletteEl.hidden = true; } }
  function renderPalette(q) {
    var items = baseItems(), out = [];
    q = q.trim();
    if (q) {
      var ql = q.toLowerCase();
      out = items.filter(function (it) { return (it.title + ' ' + it.sub).toLowerCase().indexOf(ql) > -1; }).slice(0, 6);
      if (index) {
        index.forEach(function (L) {
          if (out.length > 10) return;
          var pos = L.text.toLowerCase().indexOf(ql);
          var headHit = null;
          (L.heads || []).forEach(function (h) { if (!headHit && h.text.toLowerCase().indexOf(ql) > -1) headHit = h; });
          if (pos > -1 || headHit) {
            var at = pos > -1 ? L.text.substr(Math.max(0, pos - 30), 90) : headHit.text;
            out.push({ title: L.title, sub: L.course + ' — ' + at, href: L.href + (headHit ? '#' + headHit.id : ''), type: 'search' });
          }
        });
      }
    } else {
      out = items.slice(0, 8);
    }
    results = out; active = 0;
    pList.innerHTML = out.length ? out.map(function (it, i) {
      return '<button type="button" class="pi' + (i === 0 ? ' on' : '') + '" data-i="' + i + '">' +
        '<span class="pi-t">' + esc(it.title) + '</span><span class="pi-s">' + esc(it.sub || '') + '</span>' +
        '<span class="pi-k">' + (it.type === 'search' ? 'نتيجة' : it.type === 'action' ? 'أمر' : it.type === 'page' ? 'صفحة' : 'درس') + '</span></button>';
    }).join('') : '<div class="pi-empty">لا نتائج</div>';
  }
  function runItem(it) {
    if (!it) return;
    if (it.action === 'theme') { var b = document.getElementById('themeToggle'); if (b) b.click(); closePalette(); return; }
    if (it.action === 'export') { var d = document.getElementById('exportData'); if (d) d.click(); else location.href = 'dashboard.html'; closePalette(); return; }
    location.href = it.href;
  }
  if (paletteEl) {
    if (!index) fetch('search.json').then(function (r) { return r.json(); }).then(function (d) { index = d; }).catch(function () {});
    var pb = document.getElementById('paletteBtn');
    if (pb) pb.addEventListener('click', openPalette);
    paletteEl.addEventListener('click', function (e) { if (e.target === paletteEl) closePalette(); });
    pInput.addEventListener('input', function () { renderPalette(pInput.value); });
    pInput.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { active = Math.min(active + 1, results.length - 1); paintActive(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { active = Math.max(active - 1, 0); paintActive(); e.preventDefault(); }
      else if (e.key === 'Enter') { runItem(results[active]); }
      else if (e.key === 'Escape') { closePalette(); }
    });
    pList.addEventListener('click', function (e) {
      var b = e.target.closest('.pi'); if (!b) return;
      runItem(results[parseInt(b.getAttribute('data-i'), 10)]);
    });
    function paintActive() {
      $$('.pi', pList).forEach(function (el, i) { el.classList.toggle('on', i === active); });
    }
    document.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); paletteEl.hidden ? openPalette() : closePalette(); }
      if (e.key === 'Escape' && !paletteEl.hidden) closePalette();
    });
  }

  /* ============ NOTES + BOOKMARKS ============ */
  var bm = document.querySelector('[data-bookmark]');
  if (bm && game) {
    var lid = bm.getAttribute('data-bookmark');
    function paintBm() {
      var on = (game.bookmarks || []).indexOf(lid) > -1;
      bm.textContent = on ? '★ محفوظ في المفضلة' : '☆ حفظ في المفضلة';
      bm.classList.toggle('on', on);
    }
    bm.addEventListener('click', function () {
      game.bookmarks = game.bookmarks || [];
      var i = game.bookmarks.indexOf(lid);
      if (i > -1) game.bookmarks.splice(i, 1); else game.bookmarks.push(lid);
      saveGame(); paintBm();
    });
    paintBm();

    var noteOpen = document.querySelector('[data-note-open]');
    var box = document.getElementById('noteBox');
    var ta = document.getElementById('noteText');
    var list = document.getElementById('noteList');
    function paintNotes() {
      var notes = (game.notes && game.notes[lid]) || [];
      list.innerHTML = notes.map(function (n) {
        return '<div class="note-item"><p>' + esc(n.text) + '</p><small>' + new Date(n.at).toLocaleDateString('ar-EG') + '</small></div>';
      }).join('');
    }
    if (noteOpen) noteOpen.addEventListener('click', function () {
      box.hidden = !box.hidden; paintNotes();
      if (!box.hidden) setTimeout(function () { ta.focus(); }, 50);
    });
    var closeBtn = document.getElementById('noteClose');
    if (closeBtn) closeBtn.addEventListener('click', function () { box.hidden = true; });
    var saveBtn = document.getElementById('noteSave');
    if (saveBtn) saveBtn.addEventListener('click', function () {
      var text = ta.value.trim(); if (!text) return;
      game.notes = game.notes || {};
      (game.notes[lid] = game.notes[lid] || []).push({ text: text, at: Date.now() });
      saveGame(); ta.value = ''; paintNotes();
    });
  }

  /* ============ TERMINAL ============ */
  var termOut = document.getElementById('termOut');
  if (termOut) {
    var input = document.getElementById('termIn'), hist = [], hi = -1, cwd = '~';
    function print(html) { var d = document.createElement('div'); d.className = 'term-row'; d.innerHTML = html; termOut.appendChild(d); termOut.scrollTop = 1e6; }
    function out(t) { print('<span>' + esc(t) + '</span>'); }
    var cmds = {
      help: function () {
        out('الأوامر المتاحة:');
        [['help', 'هذه القائمة'], ['ls', 'محتويات المجلد'], ['cd <dir>', 'تنقّل بين الدروس'],
         ['cat <file>', 'اقرأ ملفًا'], ['xp', 'نقاطك ومستواك'], ['progress', 'تقدّمك في الدورات'],
         ['whoami', 'من أنت في هذه المنصة'], ['date', 'التاريخ'], ['clear', 'امسح الشاشة'],
         ['sudo', 'جرّبها'], ['matrix', 'لا شيء حقيقي، لكنها ممتعة']].forEach(function (c) {
          print('<span class="c-neon">' + c[0].padEnd(14, ' ') + '</span><span class="c-dim">' + c[1] + '</span>');
        });
      },
      ls: function () {
        var items = ['courses/', 'lessons/', 'playground.html', 'terminal.html', 'dashboard.html', 'glossary.html'];
        print('<span>' + items.map(function (i) { return '<span class="c-neon">' + i + '</span>'; }).join('   ') + '</span>');
      },
      cd: function (arg) {
        if (!arg || arg === '~' || arg === '/') { cwd = '~'; out('عدت إلى المجلد الرئيسي.'); return; }
        if (arg === '..') { cwd = '~'; out('عدت إلى المجلد الرئيسي.'); return; }
        var found = (window.__COURSES__ || []).filter(function (c) { return c.id === arg.replace('/', ''); })[0];
        if (found) { cwd = '~/' + found.id; out('أنت الآن في ' + cwd + ' — ' + found.lessons.length + ' دروس.'); }
        else out('cd: no such directory: ' + arg);
      },
      cat: function (arg) {
        if (!arg) { out('cat: missing file'); return; }
        var L = (window.__LESSONS__ || {})[arg.replace('.html', '')];
        if (L) { out(L.title); out('افتحه في المتصفح: ' + L.href); }
        else out('cat: ' + arg + ': No such file');
      },
      whoami: function () {
        out('زائر على منصة مِداد — مسار تعلّم البرمجة بالعربي.');
      },
      xp: function () {
        if (!game) { out('لا توجد بيانات بعد.'); return; }
        var L = window.Midad.levelFor(game.xp);
        out('XP: ' + game.xp + '   |   LEVEL: ' + L.lvl.name + '   |   STREAK: ' + window.Midad.streak() + ' يوم');
      },
      progress: function () {
        (window.__COURSES__ || []).forEach(function (c) {
          var d = c.lessons.filter(function (id) { return game && game.lessons && game.lessons[id]; }).length;
          out(c.id.padEnd(12, ' ') + d + '/' + c.lessons.length);
        });
      },
      date: function () { out(new Date().toString()); },
      clear: function () { termOut.innerHTML = ''; },
      sudo: function () { out('sudo: nice try. الصلاحيات محدودة هنا 🙂'); },
      matrix: function () {
        for (var i = 0; i < 8; i++) print('<span class="c-dim">' + Array.from({ length: 34 }, function () { return Math.random() > .5 ? '1' : '0'; }).join('') + '</span>');
      }
    };
    function exec(line) {
      print('<span class="c-dim">midad@platform:' + cwd + '$</span> <span>' + esc(line) + '</span>');
      var parts = line.trim().split(/\s+/), c = parts[0], arg = parts[1];
      if (!c) return;
      if (cmds[c]) cmds[c](arg); else out(c + ': command not found. اكتب help.');
    }
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') {
        var v = input.value; input.value = '';
        if (v.trim()) { hist.push(v); hi = hist.length; }
        exec(v);
      } else if (e.key === 'ArrowUp') { if (hi > 0) { hi--; input.value = hist[hi] || ''; } e.preventDefault(); }
      else if (e.key === 'ArrowDown') { if (hi < hist.length - 1) { hi++; input.value = hist[hi]; } else { hi = hist.length; input.value = ''; } e.preventDefault(); }
      else if (e.key === 'Tab') {
        e.preventDefault();
        var names = Object.keys(cmds).filter(function (n) { return n.indexOf(input.value) === 0; });
        if (names.length === 1) input.value = names[0] + ' ';
      }
    });
    document.getElementById('termWin').addEventListener('click', function () { input.focus(); });
    print('<span class="c-neon">midad shell v1.0</span> <span class="c-dim">— اكتب help</span>');
  }

  /* ============ PLAYGROUND ============ */
  var pg = document.getElementById('pgPreview');
  if (pg) {
    var h = document.getElementById('pgHtml'), c = document.getElementById('pgCss'), j = document.getElementById('pgJs');
    var log = document.getElementById('pgLog');
    function run() {
      var root = pg.shadowRoot || pg.attachShadow({ mode: 'open' });
      root.innerHTML = '<style>html,body{margin:0;padding:14px;font-family:system-ui,sans-serif;color:#111;background:#fff;font-size:14px;line-height:1.6}</style><style>' + c.value + '</style>' + h.value;
      log.textContent = '';
      function line(t) { log.textContent += t + '\n'; }
      var shim = { log: function () { line(Array.prototype.join.call(arguments, ' ')); }, error: function () { line('✗ ' + Array.prototype.join.call(arguments, ' ')); } };
      try { new Function('console', '"use strict";\n' + j.value)(shim); } catch (e) { line('✗ ' + e.message); }
    }
    document.getElementById('pgRun').addEventListener('click', run);
    var KEY = 'midad.snippets.v1';
    function snippets() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
    function paintSnips() {
      var box = document.getElementById('pgSnippets'), list = snippets();
      if (!list.length) { box.textContent = 'لا مقاطع محفوظة بعد.'; return; }
      box.innerHTML = list.map(function (s, i) {
        return '<div class="snip"><b>' + esc(s.name) + '</b><small>' + new Date(s.at).toLocaleDateString('ar-EG') + '</small>' +
          '<button class="btn btn-ghost btn-sm" data-load="' + i + '">فتح</button><button class="btn btn-ghost btn-sm" data-del="' + i + '">حذف</button></div>';
      }).join('');
    }
    document.getElementById('pgSave').addEventListener('click', function () {
      var name = prompt('اسم المقطع؟', 'مقطع ' + (snippets().length + 1));
      if (!name) return;
      var list = snippets(); list.push({ name: name, html: h.value, css: c.value, js: j.value, at: Date.now() });
      localStorage.setItem(KEY, JSON.stringify(list)); paintSnips();
    });
    document.getElementById('pgSnippets').addEventListener('click', function (e) {
      var l = e.target.closest('[data-load]'), d = e.target.closest('[data-del]'), list = snippets();
      if (l) { var s = list[+l.getAttribute('data-load')]; h.value = s.html; c.value = s.css; j.value = s.js; run(); }
      if (d) { list.splice(+d.getAttribute('data-del'), 1); localStorage.setItem(KEY, JSON.stringify(list)); paintSnips(); }
    });
    paintSnips(); run();
  }

  /* ============ INSTALL HINT ============ */
  var hint = document.getElementById('installHint'), deferred = null;
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault(); deferred = e;
    try { if (localStorage.getItem('midad.installSeen') === '1') return; } catch (err) {}
    if (hint) hint.hidden = false;
  });
  if (hint) {
    document.getElementById('installBtn').addEventListener('click', function () {
      hint.hidden = true; try { localStorage.setItem('midad.installSeen', '1'); } catch (e) {}
      if (deferred) deferred.prompt();
    });
    document.getElementById('installNo').addEventListener('click', function () {
      hint.hidden = true; try { localStorage.setItem('midad.installSeen', '1'); } catch (e) {}
    });
  }
})();
