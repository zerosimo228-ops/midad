/* مِداد — التحدي اليومي وتمارين اكتشف الخطأ */
(function () {
  'use strict';
  var M = window.Midad || null;
  if (!M) return;

  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function dayNum() { var d = new Date(); return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000); }
  function dateKey(off) {
    var d = new Date(); d.setDate(d.getDate() - (off || 0));
    return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function refresh() { if (typeof M.paintDash === 'function') M.paintDash(); }

  /* ---------------- التحدي اليومي ---------------- */
  var DAILY = [
    { q: 'ما الذي يفعله الوسم <meta name="viewport"> في صفحة HTML؟',
      o: ['يجعل الصفحة تعمل بدون إنترنت', 'يضبط عرض الصفحة على عرض شاشة الهاتف', 'يحمي الصفحة من الأخطاء', 'يضيف خطًا عربيًا'],
      a: 1, e: 'بدونه يفترض المتصفح أن الصفحة بعرض حاسوب (~980px) فيصغّرها على الهاتف، فتصبح القراءة صعبة.' },
    { q: 'أي محدد CSS يختار العنصر ذا المعرّف id="hero" فقط؟',
      o: ['.hero', '#hero', 'hero', '*hero'],
      a: 1, e: 'النقطة للكلاس (#) للمعرّف. الكلاس يتكرر، والمعرّف مرة واحدة في الصفحة.' },
    { q: 'ما ناتج: console.log(2 + "3")؟',
      o: ['5', '"23"', '23', 'خطأ'],
      a: 1, e: 'أحد الطرفين نص، فيُحوَّل الآخر إلى نص ويُدمج: "23" — نص لا رقم.' },
    { q: 'أي كلمة نستخدمها لتعريف قيمة لا تتغير أبدًا؟',
      o: ['let', 'var', 'const', 'static'],
      a: 2, e: 'const تمنع إعادة الإسناد. let للمتغيرات، وvar أسلوب قديم.' },
    { q: 'في JavaScript، ما الفرق بين == و ===؟',
      o: ['لا فرق', '=== يقارن النوع والقيمة معًا', '== أدق', '=== يعمل مع الأرقام فقط'],
      a: 1, e: '== يحوّل الأنواع قبل المقارنة (فـ "1" == 1 صحيحة)، و=== يقارن كما هي.' },
    { q: 'ما الذي يفعله event.preventDefault() داخل معالج إرسال نموذج؟',
      o: ['يحذف النموذج', 'يمنع السلوك الافتراضي (إعادة تحميل الصفحة)', 'يرسل البيانات', 'يوقف السكربت كله'],
      a: 1, e: 'بدونه يعيد المتصفح تحميل الصفحة ويفقد ما كتبته، فلا يعمل JavaScript بعده.' },
    { q: 'في Python، ما نتيجة len("برمجة")؟',
      o: ['6', '5', '7', 'خطأ'],
      a: 1, e: 'خمسة حروف: ب ر م ج ة. len تحسب عدد الحروف في النص.' },
    { q: 'أي بنية نستخدمها لتكرار عمل عددًا معروفًا من المرات في Python؟',
      o: ['while', 'for ... in range()', 'def', 'if'],
      a: 1, e: 'range(5) تعطي 0..4، وfor تمرّ عليها. while للتكرار المشروط غير المحدد العدد.' },
    { q: 'ماذا يعني أن الصفحة "متجاوبة" (responsive)؟',
      o: ['تفتح بسرعة', 'تتكيّف مع عرض الشاشة', 'تعمل بدون إنترنت', 'تدعم اللغة العربية'],
      a: 1, e: 'التجاوب يعني أن التخطيط يتغير مع عرض الشاشة، لا أن السرعة عالية.' },
    { q: 'ما وظيفة localStorage؟',
      o: ['يحفظ بيانات على السيرفر', 'يحفظ نصًا في متصفح المستخدم يبقى بعد الإغلاق', 'يخزّن الملفات', 'يسرّع الصفحة'],
      a: 1, e: 'مخزن محلي دائم في المتصفح، يبقى بعد إغلاق التبويب، ولا يُرفع لأي سيرفر.' },
    { q: 'أي وسم يستخدم لعنوان الصفحة الرئيسي؟',
      o: ['<head>', '<h1>', '<title>', '<header>'],
      a: 1, e: '<h1> هو العنوان الظاهر في الصفحة. <title> يظهر في تبويب المتصفح.' },
    { q: 'ما الذي يفعله try / except في Python؟',
      o: ['يكرّر الكود', 'يمسك الخطأ ويمنع توقف البرنامج', 'يعرّف دالة', 'يقرأ ملفًا'],
      a: 1, e: 'try ينفّذ، وإن حدث خطأ ينتقل إلى except بدل أن يتوقف البرنامج كله.' },
    { q: 'ما ناتج [1,2,3].map(n => n * 2)؟',
      o: ['[2,4,6]', '[1,2,3,1,2,3]', '12', 'خطأ'],
      a: 0, e: 'map تُرجع مصفوفة جديدة بنفس الطول بعد تطبيق الدالة على كل عنصر.' },
    { q: 'لماذا نضع سكربت JavaScript قبل نهاية </body> أو نستخدم defer؟',
      o: ['ليعمل أسرع', 'لأن العناصر تكون قد وُجدت في الصفحة', 'لأنه إلزامي', 'ليعمل على الهاتف فقط'],
      a: 1, e: 'لو نفّذ السكربت قبل وجود العنصر، سيعيد getElementById قيمة null فيتعطل.' },
    { q: 'ما وظيفة display: flex على حاوية؟',
      o: ['يخفي العناصر', 'يرتّب الأبناء في صف أو عمود بسهولة', 'يضيف حدودًا', 'يجعل النص عريضًا'],
      a: 1, e: 'flex توزّع الأبناء على محور واحد، مع تحكم في المحاذاة والمسافات.' },
    { q: 'في Python، ما الذي يميّز الكتلة داخل if؟',
      o: ['الأقواس {}', 'المسافة البادئة (الإزاحة)', 'كلمة end', 'الفاصلة المنقوطة'],
      a: 1, e: 'Python تعتمد الإزاحة (4 مسافات عادة) لتحديد ما داخل الكتلة، لا الأقواس.' }
  ];

  function dailyState() {
    var g = M.game;
    g.daily = g.daily || { dates: {}, best: 0 };
    return g.daily;
  }
  function dailyStreak(st) {
    var n = 0;
    for (var i = 0; i < 400; i++) { if (st.dates[dateKey(i)]) n++; else if (i === 0) continue; else break; }
    return n;
  }
  function renderDaily() {
    var boxes = document.querySelectorAll('[data-daily]');
    if (!boxes.length) return;
    var it = DAILY[dayNum() % DAILY.length];
    var st = dailyState(), k = dateKey(), done = !!st.dates[k], streak = dailyStreak(st);
    var html = '<div class="daily-q">' + esc(it.q) + '</div><div class="daily-opts">';
    for (var i = 0; i < it.o.length; i++) {
      html += '<button type="button" class="daily-opt" data-i="' + i + '">' + esc(it.o[i]) + '</button>';
    }
    html += '</div><div class="daily-foot"><span>سلسلة التحدي: <b>' + streak + '</b> يوم</span><span>+40 XP عند الحل الصحيح</span></div>';
    if (done) {
      html = '<div class="daily-q">' + esc(it.q) + '</div>' +
        '<div class="daily-done">تم حل تحدي اليوم. عد غدًا لتحدٍّ جديد — سلسلتك الآن <b>' + streak + '</b> يوم.</div>' +
        '<div class="daily-exp">' + esc(it.e) + '</div>';
    }
    Array.prototype.forEach.call(boxes, function (box) {
      box.innerHTML = html;
      if (done) return;
      box.querySelectorAll('.daily-opt').forEach(function (b) {
        b.addEventListener('click', function () {
          var pick = +b.getAttribute('data-i');
          if (pick === it.a) {
            st.dates[k] = 1;
            st.best = Math.max(st.best || 0, dailyStreak(st));
            M.game.xp += 40;
            M.save(); refresh(); renderDaily();
          } else {
            b.classList.add('is-wrong');
            var exp = box.querySelector('.daily-exp');
            if (!exp) { exp = document.createElement('div'); exp.className = 'daily-exp'; box.appendChild(exp); }
            exp.textContent = 'ليست الإجابة الصحيحة. أعد التفكير — أو عد غدًا لسؤال جديد.';
          }
        });
      });
    });
  }

  /* ---------------- اكتشف الخطأ ---------------- */
  function runJs(code) {
    var out = [];
    var con = { log: function () { out.push(Array.prototype.slice.call(arguments).map(String).join(' ')); } };
    try { new Function('console', code)(con); } catch (e) { return { err: String(e && e.message || e), out: out }; }
    return { out: out };
  }
  function indented(code) {
    var lines = code.replace(/\r/g, '').split('\n');
    for (var i = 0; i < lines.length - 1; i++) {
      if (/^\s*def\s+\w+\(.*\):\s*$/.test(lines[i]) && /^(\s{2,}|\t)\S/.test(lines[i + 1])) return true;
    }
    return false;
  }

  var BUGS = [
    {
      id: 'b1', title: 'وسم لم يُغلق', lang: 'HTML', xp: 40,
      brief: 'العنوان لا يظهر كعنوان في المتصفح. الكود يحتوي خطأً في الوسم.',
      code: '<h1>مرحبًا بالعالم<h1>\n<p>هذه أول صفحة أكتبها.</p>',
      hint: 'افتح الوسم وأغلقه: <h1> ... </h1>',
      test: function (c) {
        var open = (c.match(/<h1[\s>]/g) || []).length, close = (c.match(/<\/h1>/g) || []).length;
        return open === 1 && close === 1;
      }, why: 'الوسم لم يُغلق، فالمتصفح يعتبر كل ما بعده جزءًا من العنوان.'
    },
    {
      id: 'b2', title: 'محدد الكلاس ناقص', lang: 'CSS', xp: 40,
      brief: 'القاعدة لا تُطبَّق على العنصر <div class="card">. انظر إلى المحدد.',
      code: 'card {\n  color: #ffffff;\n  padding: 20px;\n}',
      hint: 'الكلاس يُكتب بنقطة قبله: .card',
      test: function (c) { return /\.card\s*\{/.test(c); },
      why: 'بدون النقطة، CSS تبحث عن وسم اسمه card، وهو غير موجود.'
    },
    {
      id: 'b3', title: 'إسناد بدل مقارنة', lang: 'JavaScript', xp: 40,
      brief: 'الشرط صحيح دائمًا مهما كان عمر المستخدم. السبب حرف واحد.',
      code: 'let age = 20;\nif (age = 18) {\n  console.log("بالغ");\n}',
      hint: 'للمقارنة نستخدم === لا =',
      test: function (c) {
        if (/if\s*\(\s*[A-Za-z_$][\w$]*\s*=[^=]/.test(c)) return false;
        return /===|!==/.test(c);
      }, why: 'علامة = تُسند قيمة، و=== تقارن. الإسناد داخل الشرط يعطي قيمة صحيحة دائمًا.'
    },
    {
      id: 'b4', title: 'حلقة تتجاوز آخر عنصر', lang: 'JavaScript', xp: 50,
      brief: 'المجموع يظهر NaN بدل 12. الخطأ في شرط الحلقة.',
      code: 'const nums = [3, 7, 2];\nlet sum = 0;\nfor (let i = 0; i <= nums.length; i++) {\n  sum += nums[i];\n}\nconsole.log(sum);',
      hint: 'آخر فهرس صالح هو length - 1، فالشرط يجب أن يكون i < nums.length',
      test: function (c) {
        var r = runJs(c);
        return !r.err && r.out.length && r.out[r.out.length - 1].trim() === '12';
      }, why: 'عند i = 3 يكون nums[3] غير موجود (undefined)، فتصبح النتيجة NaN.'
    },
    {
      id: 'b5', title: 'دالة لا تُرجع شيئًا', lang: 'JavaScript', xp: 50,
      brief: 'console.log(double(5)) يطبع undefined. احسب الناتج وأرجعه.',
      code: 'function double(n) {\n  n * 2;\n}\nconsole.log(double(5));',
      hint: 'أضف return قبل العملية',
      test: function (c) {
        var r = runJs(c);
        return !r.err && r.out.length && r.out[r.out.length - 1].trim() === '10';
      }, why: 'الدالة بدون return تُرجع undefined، حتى لو حسبت الناتج في سطرها.'
    },
    {
      id: 'b6', title: 'إزاحة Python', lang: 'Python', xp: 40,
      brief: 'Python ترفض تشغيل هذا الملف: IndentationError. صحّح الكتلة.',
      code: 'def greet(name):\nprint("مرحبًا " + name)\n\ngreet("إسلام")',
      hint: 'كل ما داخل الدالة يجب أن يكون مُزاحًا 4 مسافات إلى الداخل',
      test: function (c) { return indented(c); },
      why: 'Python تحدد الكتلة بالإزاحة. سطر print بلا إزاحة يبدو خارج الدالة، وهذا خطأ.'
    },
    {
      id: 'b7', title: 'الصفحة مصغّرة على الهاتف', lang: 'HTML', xp: 40,
      brief: 'الصفحة تظهر صغيرة جدًا على الهاتف وتحتاج تكبيرًا بالأصابع. وسم واحد ناقص.',
      code: '<head>\n  <meta charset="utf-8">\n  <title>صفحتي</title>\n</head>\n<body>\n  <h1>مرحبًا</h1>\n</body>',
      hint: 'أضف: <meta name="viewport" content="width=device-width, initial-scale=1">',
      test: function (c) { return /<meta[^>]+name=["']?viewport["']?/i.test(c) && /width\s*=\s*device-width/i.test(c); },
      why: 'بدون viewport يفترض المتصفح عرضًا كبيرًا ويصغّر الصفحة، فيصغر كل نص فيها.'
    },
    {
      id: 'b8', title: 'العنصر غير موجود بعد', lang: 'JavaScript', xp: 50,
      brief: 'تظهر رسالة "Cannot read properties of null". السكربت يعمل قبل وجود الزر.',
      code: '<head>\n  <script>\n    document.getElementById("btn").addEventListener("click", function () {\n      alert("تم");\n    });\n  </script>\n</head>\n<body>\n  <button id="btn">اضغط</button>\n</body>',
      hint: 'أضف defer إلى وسم <script>، أو انقل السكربت بعد الزر',
      test: function (c) {
        if (/\bdefer\b/.test(c)) return true;
        var s = c.indexOf('<script'), b = c.indexOf('id="btn"') >= 0 ? c.indexOf('id="btn"') : c.indexOf("id='btn'");
        return s >= 0 && b >= 0 && s > b;
      }, why: 'المتصفح ينفّذ السكربت في مكانه؛ قبل الزر لا يوجد عنصر، فـ getElementById يعيد null.'
    }
  ];

  function bugState() { M.game.bugs = M.game.bugs || {}; return M.game.bugs; }

  function renderBugs() {
    var root = document.getElementById('bugRoot');
    if (!root) return;
    var st = bugState();
    var html = '';
    BUGS.forEach(function (b, idx) {
      var solved = !!st[b.id];
      html += '<article class="task bug" data-bug="' + b.id + '">' +
        '<div class="top"><h3>' + esc(b.title) + '</h3><span class="chip">' + b.lang + '</span></div>' +
        '<p>' + esc(b.brief) + '</p>' +
        '<div class="bug-edit"><textarea spellcheck="false" data-code="' + b.id + '" aria-label="حل التمرين ' + (idx + 1) + '">' + esc(b.code) + '</textarea></div>' +
        '<div class="meta"><span class="xp-tag">+' + b.xp + ' XP</span>' +
        '<button class="btn btn-primary btn-sm" type="button" data-check="' + b.id + '">افحص الحل</button>' +
        '<button class="btn btn-ghost btn-sm" type="button" data-hint="' + b.id + '">تلميح</button>' +
        (solved ? '<span class="bug-ok">✓ محلول</span>' : '') +
        '</div><div class="bug-msg" data-msg="' + b.id + '"></div></article>';
    });
    root.innerHTML = html;

    root.querySelectorAll('[data-check]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var id = btn.getAttribute('data-check');
        var b = BUGS.filter(function (x) { return x.id === id; })[0];
        var ta = root.querySelector('[data-code="' + id + '"]');
        var msg = root.querySelector('[data-msg="' + id + '"]');
        var ok = false;
        try { ok = !!b.test(ta.value); } catch (e) { ok = false; }
        if (ok) {
          var first = !bugState()[id];
          bugState()[id] = 1;
          if (first) { M.game.xp += b.xp; }
          M.save(); refresh();
          msg.className = 'bug-msg is-ok';
          msg.textContent = first ? 'صحيح. أصلحت الخطأ وربحت ' + b.xp + ' نقطة خبرة.' : 'صحيح. هذا التمرين محلول عندك بالفعل.';
          var foot = btn.parentNode;
          if (!foot.querySelector('.bug-ok')) { var s = document.createElement('span'); s.className = 'bug-ok'; s.textContent = '✓ محلول'; foot.appendChild(s); }
        } else {
          msg.className = 'bug-msg is-no';
          msg.textContent = 'ليس بعد. اقرأ الكود سطرًا سطرًا: ما الذي سيراه المتصفح أو المفسّر هنا؟';
        }
      });
    });
    root.querySelectorAll('[data-hint]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var id = btn.getAttribute('data-hint');
        var b = BUGS.filter(function (x) { return x.id === id; })[0];
        var msg = root.querySelector('[data-msg="' + id + '"]');
        msg.className = 'bug-msg is-hint';
        msg.textContent = 'تلميح: ' + b.hint;
      });
    });
  }

  function init() { renderDaily(); renderBugs(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
