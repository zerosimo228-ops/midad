# -*- coding: utf-8 -*-
"""يبني موقع مِداد الثابت من ملفات المحتوى."""
import os, re, sys, json, html, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from highlight import highlight, esc

DATA_JS = ''
SITE = {
    'name': 'مِداد',
    'tagline': 'تعلّم البرمجة بالعربي',
    'desc': 'مسار عربي متكامل لتعلّم البرمجة من الصفر: HTML و CSS، ثم JavaScript، ثم Python. دروس مكتوبة، أمثلة كود، تمارين، وتقدّم محفوظ في متصفحك.',
}

ICON = {
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>',
    'moon': '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>',
    'sun': '<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    'copy': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    'book': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2Z"/></svg>',
    'code': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/></svg>',
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>',
    'save': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2Z"/><path d="M17 21v-8H7v8M7 3v5h8"/></svg>',
}

def head(title, desc, root, extra_class=''):
    return '''<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#F6F5F1">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<link rel="icon" href="%sassets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="%smanifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="مِداد">
<link rel="stylesheet" href="%sassets/css/style.css">
<script>
(function(){try{var s=JSON.parse(localStorage.getItem('midad.progress.v1')||'{}');
var t=s&&s.theme?s.theme:'dark';
document.documentElement.setAttribute('data-theme',t);}catch(e){}})();
</script>
</head>
<body class="%s">''' % (esc(title), esc(desc), esc(title), esc(desc), root, root, root, extra_class) + BOOT

def header(root, active=''):
    def cls(k):
        return ' class="is-active"' if k == active else ''
    nav = [('dashboard','لوحة التقدّم','dashboard.html'),
           ('map','المسار','map.html'),
           ('courses','الدورات','index.html#courses'),
           ('challenges','تمارين','challenges.html'),
           ('projects','مشاريع','projects.html'),
           ('bugs','اكتشف الخطأ','bugs.html')]
    links = ''.join('<a href="%s%s"%s>%s</a>' % (root, href, cls(key), label) for key, label, href in nav)
    return """<header class="site-header">
  <div class="wrap">
    <a class="brand" href="%sindex.html">
      <span class="mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7-4-4-7 7-1 4 4 1z"/><path d="M18 13l-4-4 1.5-1.5a2.1 2.1 0 0 1 3 0l1 1a2.1 2.1 0 0 1 0 3L18 13z"/></svg></span>
      <span>%s<small>%s</small></span>
    </a>
    <nav class="nav">%s
      <a class="nav-cta btn btn-primary btn-sm" href="%slessons/html-css/01.html">ابدأ التعلّم</a>
      <button class="icon-btn palette-btn" id="paletteBtn" type="button" aria-label="بحث سريع (Ctrl+K)" title="Ctrl+K">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      </button>
      <button class="icon-btn" id="themeToggle" type="button" aria-label="تبديل الوضع الليلي">%s%s</button>
    </nav>
  </div>
</header>""" % (root, SITE['name'], SITE['tagline'], links, root, ICON['moon'], ICON['sun'])

def footer(root):
    html = """<footer class="site-footer">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <a class="brand" href="%sindex.html">
          <span class="mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7-4-4-7 7-1 4 4 1z"/></svg></span>
          <span>%s<small>%s</small></span>
        </a>
        <p style="color:var(--ink-3);font-size:13px;margin-top:12px;max-width:30ch;line-height:1.8">مسار عربي كامل لتعلّم البرمجة من الصفر: HTML و CSS، ثم JavaScript، ثم Python.</p>
      </div>
      <div><h5>المسار</h5><ul>
        <li><a href="%smap.html">خريطة التعلّم</a></li>
        <li><a href="%scourses/html-css.html">HTML و CSS</a></li>
        <li><a href="%scourses/javascript.html">JavaScript</a></li>
        <li><a href="%scourses/python.html">Python</a></li>
      </ul></div>
      <div><h5>تطبيق</h5><ul>
        <li><a href="%schallenges.html">تمارين ومسائل</a></li>
        <li><a href="%sprojects.html">مشاريع كاملة</a></li>
        <li><a href="%sdashboard.html">لوحة التقدّم</a></li>
      </ul></div>
      <div><h5>عن المنصة</h5><ul>
        <li><a href="%sindex.html#how">كيف تعمل</a></li>
        <li><a href="%sindex.html#courses">الدورات</a></li>
        <li><a href="%sREADME.md">دليل التشغيل</a></li>
      </ul></div>
    </div>
    <div class="fbot">
      <span>%s — %s. تقدّمك محفوظ في متصفحك، بلا حسابات.</span>
      <span>24 درسًا · 3 دورات · 0 خادم</span>
    </div>
  </div>
</footer>
<div id="palette" hidden>
  <div class="palette-box" role="dialog" aria-modal="true" aria-label="بحث سريع">
    <input id="paletteInput" placeholder="ابحث عن درس، صفحة، أو اكتب أمرًا…" autocomplete="off">
    <div id="paletteList"></div>
    <div class="palette-foot"><span>↑↓ تنقل</span><span>Enter فتح</span><span>Esc إغلاق</span></div>
  </div>
</div>
<div id="installHint" hidden><span>ثبّت مِداد على شاشتك الرئيسية للوصول السريع والعمل دون إنترنت.</span><button type="button" id="installBtn">تثبيت</button><button type="button" id="installNo" aria-label="إغلاق">×</button></div>
%s<script src="%sassets/js/app.js"></script>
<script src="%sassets/js/platform.js"></script>
<script src="%sassets/js/editor.js"></script>
<script src="%sassets/js/features.js"></script>
<script>if('serviceWorker' in navigator && location.protocol!=='file:'){navigator.serviceWorker.register('%s../sw.js').catch(function(){})}</script>
</body>
</html>""" % (root, SITE['name'], SITE['tagline'], root, root, root, root, root, root, root, root, root, root, SITE['name'], SITE['tagline'], DATA_JS, root, root, root, root, root)
    html = html.replace(
        '<li><a href="%sdashboard.html">' % root,
        '<li><a href="%sbugs.html">اكتشف الخطأ</a></li>\n        <li><a href="%sdashboard.html">' % (root, root))
    html = html.replace(
        '<script src="%sassets/js/features.js"></script>' % root,
        '<script src="%sassets/js/features.js"></script>\n<script src="%sassets/js/extras.js"></script>\n<script src="%sassets/js/steps.js"></script>' % (root, root, root))
    return html

BOOT = """<div id="boot"  aria-hidden="true"><div class="log">
<span class="dim">midad@platform:~$</span> <span>init --track=web</span>
<span class="dim">[ok]</span> <span>loading curriculum .......... 24 lessons</span>
<span class="dim">[ok]</span> <span>local progress store ........ ready</span>
<span class="dim">[ok]</span> <span>runtime: browser sandbox .... ready</span>
<span class="ok">&gt; welcome. ابدأ من حيث شئت.</span>
</div><button class="skip" type="button" onclick="document.getElementById('boot').classList.add('hide')">skip</button></div>
"""

CODE_RE = re.compile(r'\[\[code:([a-z]+)(?:[ \t]+([^\]\n]+))?\n(.*?)\n\]\]', re.S)

def codeblock(lang, name, code):
    label = {'html':'html','css':'css','js':'javascript','py':'python','bash':'terminal'}.get(lang, lang)
    name_html = ('<span class="cb-name">%s</span>' % esc(name)) if name else ''
    return ('<div class="codeblock" dir="ltr"><div class="cb-head">'
            '<span class="cb-lang">%s</span>%s'
            '<button class="copy" type="button" aria-label="نسخ الكود">%s نسخ</button>'
            '</div><pre><code>%s</code></pre></div>') % (label, name_html, ICON['copy'], highlight(code, lang))

AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F]')
LAT_RE = re.compile(r'[A-Za-z0-9<>=/*#!{}\[\]()]')

def bidi(text):
    """يعزل المقاطع اللاتينية والرموز، ويحوّل {{...}} إلى كود مضمّن."""
    out = []
    for chunk in re.split(r'(\{\{.*?\}\})', text):
        if chunk.startswith('{{') and chunk.endswith('}}'):
            out.append('<code class="iq" dir="ltr">%s</code>' % esc(chunk[2:-2]))
            continue
        for part in re.split(r'(\s+)', chunk):
            if part.strip() and not AR_RE.search(part) and LAT_RE.search(part):
                out.append('<bdi dir="ltr">%s</bdi>' % esc(part))
            else:
                out.append(esc(part))
    return ''.join(out)

def render_body(body):
    def repl(m):
        return codeblock(m.group(1), (m.group(2) or '').strip(), m.group(3))
    out = CODE_RE.sub(repl, body)
    n = [0]
    def hid(m):
        n[0] += 1
        return '<h2 id="s%d">%s</h2>' % (n[0], m.group(1))
    return re.sub(r'<h2>(.*?)</h2>', hid, out)

def sidebar(course, root, current=None):
    total = len(course['lessons'])
    items = []
    for i, l in enumerate(course['lessons'], 1):
        lid = '%s-%02d' % (course['id'], i)
        cls = ' class="is-current"' if current == i else ''
        items.append('<li><a href="%slessons/%s/%02d.html" data-lesson="%s"%s><span class="n">%02d</span><span>%s</span></a></li>'
                     % (root, course['id'], i, lid, cls, i, esc(l['title'])))
    return '''<aside class="side">
  <div class="side-card collapsible">
    <button class="side-toggle" type="button" aria-expanded="false">
      <span>دروس الدورة</span>
      <span class="tr"><span class="chip">%d درس</span><svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></span>
    </button>
    <div class="side-progress" style="margin-bottom:14px">
      <div class="progress-note"><span>تقدّمك</span><span data-count>0 من %d</span></div>
      <div class="bar" data-progress="%s"><i></i></div>
    </div>
    <h4>دروس الدورة <b>%02d/%02d</b></h4>
    <ul class="lesson-list">%s</ul>
    <div style="margin-top:14px;padding-top:14px;border-top:1px solid var(--line-2)">
      <a href="%scourses/%s.html" style="font-size:13px;color:var(--ink-3)">← صفحة الدورة</a>
    </div>
  </div>
</aside>''' % (total, total, course['id'], (current or 0), total, ''.join(items), root, course['id'])

def quiz_html(lesson, cid, idx):
    qs = []
    for n, q in enumerate(lesson['quiz'], 1):
        opts = []
        for oi, o in enumerate(q['options']):
            opts.append('<label><input type="radio" name="q%d-%d" value="%d"><span>%s</span></label>'
                        % (idx, n, oi, bidi(o)))
        qs.append('''<div class="q" data-correct="%d" data-explain="%s">
  <p>%d. %s</p>
  %s
  <div class="fb"></div>
</div>''' % (q['correct'], esc(q['explain']), n, bidi(q['q']), '\n  '.join(opts)))
    return '''<div class="quiz" data-lesson-id="%s-%02d">
  <div class="qz-head"><span class="tag">اختبار قصير</span><h3>هل فهمت الدرس؟</h3></div>
  <p class="qz-sub">%d أسئلة. اختر إجابة واحدة لكل سؤال — ستظهر لك النتيجة والشرح فورًا.</p>
  %s
  <div class="qz-foot">
    <span class="qz-score" data-score></span>
    <button class="btn btn-ghost btn-sm" type="button" data-retry style="display:none">أعد المحاولة</button>
  </div>
</div>''' % (cid, idx, len(lesson['quiz']), '\n  '.join(qs))

VISIBLE = re.compile(r'<(h1|h2|h3|p|div|ul|ol|section|article|a |img|table|form|button|span)', re.I)

def first_code(lesson, course_id=''):
    blocks = [(m.group(1), m.group(3).strip('\n')) for m in CODE_RE.finditer(lesson['body'])]
    if not blocks:
        return None
    if course_id == 'html-css':
        for lang, code in blocks:
            if lang == 'html' and VISIBLE.search(code):
                return lang, code
        for lang, code in blocks:
            if lang == 'css':
                return 'css', code
    pref = {'javascript': 'js', 'python': 'py', 'html-css': 'html'}.get(course_id, 'html')
    for lang, code in blocks:
        if lang == pref:
            return lang, code
    return blocks[0]

def editor_block(course, lesson):
    fc = first_code(lesson, course['id'])
    if not fc:
        return ''
    lang, code = fc
    name = {'html': 'index.html', 'css': 'style.css', 'js': 'app.js', 'py': 'main.py'}.get(lang, 'code.txt')
    runnable = lang in ('html', 'js', 'css')
    if lang == 'css':
        name = 'style.css'
    body = ('<div class="ed-code"><pre class="hl" aria-hidden="true"></pre>'
            '<textarea spellcheck="false" aria-label="محرر الكود">%s</textarea></div>' % esc(code))
    if runnable:
        out = '<div class="out" role="status" aria-live="polite"></div>'
        btn = '<button class="run" type="button">▶ تشغيل</button>'
        note = 'يعمل داخل صندوق معزول في متصفحك — لا يصل إلى أي خادم.'
    else:
        out = '<div class="out term">Python لا يعمل داخل المتصفح.\n\nشغّله على جهازك:\n  python3 main.py\n\nأو اقرأ الكود وتوقّع الناتج قبل أن تجرّبه.</div>'
        btn = ''
        note = 'Python يحتاج مفسّرًا على جهازك؛ هنا تقرأ وتعدّل فقط.'
    return """<div class="editor" data-lang="%s" data-run="%d">
  <div class="ed-head"><span class="tag">sandbox</span><h3>جرّب الكود</h3><span class="file">%s</span>%s</div>
  <div class="ed-body">%s%s</div>
  <div class="ed-foot"><span class="note">%s</span></div>
</div>""" % (lang, 1 if runnable else 0, name, btn, body, out, note)

# ---------- التمارين التفاعلية ----------
STEP_LABELS = {'mcq': 'اختيار من متعدد', 'blank': 'أكمل الفراغ', 'order': 'رتّب السطور', 'run': 'اكتب وشغّل'}

def load_steps():
    p = os.path.join(ROOT, 'content', 'steps.py')
    if not os.path.exists(p):
        return {}
    spec = importlib.util.spec_from_file_location('steps_mod', p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, 'STEPS', {})

STEPS = load_steps()

STEP_SHELL = u"""<section class="step" data-i="%d" data-t="%s">
  <div class="step-head"><span class="step-n">%02d</span><span class="step-kind">%s</span><span class="step-xp">+%d XP</span></div>
  <p class="step-q">%s</p>
  <div class="step-body"></div>
  <div class="step-fb" hidden></div>
</section>"""

def step_shell(step, i, lid):
    return STEP_SHELL % (i, step['t'], i + 1, STEP_LABELS.get(step['t'], ''), step.get('xp', 15), bidi(step['q']))

def interleave(body_html, steps, lid):
    if not steps:
        return body_html
    parts = body_html.split('<h2')
    chunks = [parts[0]] + ['<h2' + x for x in parts[1:]]
    n, s = len(chunks), len(steps)
    targets = []
    for i in range(s):
        t = int(round((i + 1) * n / (s + 1))) - 1
        targets.append(max(0, min(n - 1, t)))
    out, si = [], 0
    for ci, ch in enumerate(chunks):
        out.append(ch)
        while si < s and targets[si] <= ci:
            out.append(step_shell(steps[si], si, lid))
            si += 1
    while si < s:
        out.append(step_shell(steps[si], si, lid))
        si += 1
    return ''.join(out)

def steps_payload(lid):
    steps = STEPS.get(lid, [])
    if not steps:
        return ''
    data = json.dumps(steps, ensure_ascii=False).replace('</', '<\\/')
    gate = ' data-gate="1"' if any(x.get('gate') for x in steps) else ''
    return '<script type="application/json" id="stepData" data-lesson="%s"%s>%s</script>' % (lid, gate, data)


def lesson_page(course, idx, lesson):
    root = '../../'
    total = len(course['lessons'])
    lid = '%s-%02d' % (course['id'], idx)
    prev_l = course['lessons'][idx - 2] if idx > 1 else None
    next_l = course['lessons'][idx] if idx < total else None
    exercises = ''.join('<li>%s</li>' % e for e in lesson['exercises'])
    pager = ['<div class="pager">']
    if prev_l:
        pager.append('<a href="%02d.html"><span>الدرس السابق</span><b>%s</b></a>' % (idx - 1, esc(prev_l['title'])))
    else:
        pager.append('<a href="%scourses/%s.html"><span>السابق</span><b>صفحة الدورة</b></a>' % (root, course['id']))
    if next_l:
        pager.append('<a class="next-item" href="%02d.html"><span>الدرس التالي</span><b>%s</b></a>' % (idx + 1, esc(next_l['title'])))
    else:
        pager.append('<a class="next-item" href="%scourses/%s.html"><span>انتهت الدورة</span><b>مراجعة الدورة</b></a>' % (root, course['id']))
    pager.append('</div>')
    next_href = ('%02d.html' % (idx + 1)) if next_l else ('%scourses/%s.html' % (root, course['id']))
    next_label = ('الدرس التالي: ' + esc(next_l['title'])) if next_l else 'العودة إلى الدورة'
    page = head('%s — %s | %s' % (lesson['title'], course['title'], SITE['name']), lesson['summary'], root, 'lesson-page') + header(root)
    page += """
<main>
  <div class="wrap">
    <div class="layout" data-course="%(cid)s" data-total="%(total)d">
      %(side)s
      <article class="article" data-current-lesson="%(lid)s">
        <div class="crumbs">
          <a href="%(root)sindex.html">الرئيسية</a><span class="sep">/</span>
          <a href="%(root)scourses/%(cid)s.html">%(course)s</a><span class="sep">/</span>
          <span>الدرس %(nn)02d</span>
        </div>
        <h1>%(title)s</h1>
        <div class="lesson-tools">
          <button class="btn btn-ghost btn-sm" type="button" data-bookmark="%(lid)s">☆ حفظ في المفضلة</button>
          <button class="btn btn-ghost btn-sm" type="button" data-note-open="%(lid)s">+ ملاحظة على الدرس</button>
        </div>
        <div class="note-box" id="noteBox" hidden>
          <textarea id="noteText" placeholder="اكتب ملاحظة لنفسك…"></textarea>
          <div class="note-actions"><button class="btn btn-primary btn-sm" type="button" id="noteSave">حفظ الملاحظة</button><button class="btn btn-ghost btn-sm" type="button" id="noteClose">إغلاق</button></div>
          <div id="noteList"></div>
        </div>
        <div class="lesson-meta">
          <span class="chip soft">الدرس %(nn)02d من %(total)02d</span>
          <span class="chip">%(min)d دقيقة</span>
          %(stepchip)s
          <span>%(course)s</span>
        </div>
        <div class="prose">%(body)s</div>
        %(stepdata)s
        %(editor)s
        <div class="exercise">
          <div class="ex-head"><span class="tag">تمارين</span><h3>طبّق ما تعلّمته</h3></div>
          <ol>%(exercises)s</ol>
        </div>
        %(quiz)s
        <div class="lesson-foot">
          <button class="btn btn-primary btn-sm" type="button" id="markDone">%(check)s إكمال الدرس</button>
          <span class="done-badge">%(check)s تم إكمال الدرس</span>
          <a class="btn btn-ghost btn-sm next" id="nextLink" href="%(next_href)s">%(next_label)s</a>
        </div>
        %(pager)s
      </article>
    </div>
  </div>
</main>
""" % {'cid': course['id'], 'total': total, 'side': sidebar(course, root, idx), 'lid': lid,
       'root': root, 'course': esc(course['title']), 'nn': idx, 'title': esc(lesson['title']),
       'min': lesson['minutes'],
       'body': interleave(render_body(lesson['body']), STEPS.get(lid, []), lid),
       'stepchip': ('<span class="chip soft" data-step-count>0 من %d تمارين</span>' % len(STEPS[lid])) if STEPS.get(lid) else '',
       'stepdata': steps_payload(lid),
       'editor': editor_block(course, lesson), 'exercises': exercises,
       'quiz': quiz_html(lesson, course['id'], idx), 'check': ICON['check'],
       'next_href': next_href, 'next_label': next_label, 'pager': ''.join(pager)}
    return page + footer(root)

def course_page(course):
    root = '../'
    total = len(course['lessons'])
    minutes = sum(l['minutes'] for l in course['lessons'])
    rows = []
    for i, l in enumerate(course['lessons'], 1):
        rows.append('''<a class="lesson-row" href="%slessons/%s/%02d.html" data-lesson="%s-%02d">
  <span class="n">%02d</span>
  <span class="body"><h3>%s</h3><p>%s</p></span>
  <span class="tm">%d min</span>
</a>''' % (root, course['id'], i, course['id'], i, i, esc(l['title']), esc(l['summary']), l['minutes']))
    outcomes = ''.join('<li>%s%s</li>' % (ICON['check'], o) for o in course['outcomes'])
    return head('%s | %s' % (course['title'], SITE['name']), course['desc'], root, 'course-page') + header(root) + '''
<main>
  <section class="course-hero">
    <div class="wrap">
      <div class="course-icon %s">%s</div>
      <div class="course-body">
        <h1>%s</h1>
        <div class="en">%s</div>
        <p>%s</p>
        <div class="course-meta">
          <span class="chip soft">%d دروس</span>
          <span class="chip">%d دقيقة</span>
          <span class="chip">%s</span>
          <span class="chip">%s</span>
        </div>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="layout" data-course="%s" data-total="%d">
      %s
      <div class="course-main">
        <div class="panel">
          <h2>ماذا ستتعلّم في هذه الدورة</h2>
          <ul class="learn-list">%s</ul>
        </div>
        <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin:26px 0 14px">
          <h2 style="margin:0">الدروس</h2>
          <span class="chip">%d درسًا</span>
        </div>
        <div class="lesson-rows">%s</div>
        <div class="panel" style="margin-top:24px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
          <div style="flex:1;min-width:200px">
            <b style="display:block;font-size:16px">جاهز للبدء؟</b>
            <span style="font-size:14px;color:var(--ink-2)">ابدأ من الدرس الأول، وتقدّمك سيُحفظ تلقائيًا في هذا المتصفح.</span>
          </div>
          <a class="btn btn-primary" href="%slessons/%s/01.html">ابدأ الدرس الأول %s</a>
        </div>
      </div>
    </div>
  </div>
</main>
''' % (course['icon'], esc(course['icon_label']), esc(course['title']), esc(course['en']), course['desc'],
       total, minutes, course['level'], esc(course['tools']),
       course['id'], total, sidebar(course, root, None), outcomes, total, ''.join(rows),
       root, course['id'], ICON['arrow']) + footer(root)

def index_page(courses):
    cards = []
    for c in courses:
        cards.append('''<a class="course-card" href="courses/%s.html" data-course="%s" data-total="%d" data-card-course="%s">
  <div class="top">
    <span class="course-icon %s">%s</span>
    <span class="chip" data-card-state>لم تبدأ بعد</span>
  </div>
  <h3>%s</h3>
  <div class="en">%s</div>
  <p>%s</p>
  <div class="foot">
    <span>%d دروس · ~%d دقيقة</span>
    <span class="go">ابدأ الدورة %s</span>
  </div>
</a>''' % (c['id'], c['id'], len(c['lessons']), c['id'], c['icon'], esc(c['icon_label']),
           esc(c['title']), esc(c['en']), c['card_desc'], len(c['lessons']),
           sum(l['minutes'] for l in c['lessons']), ICON['arrow']))
    steps = [
        ('01', 'أساسيات الويب', 'HTML · CSS', 'تبني صفحات حقيقية: بنية، تنسيق، تخطيط، وتصميم يعمل على الجوال. هذه الدورة وحدها تكفي لتصنع موقعًا كاملًا.'),
        ('02', 'لغة التفاعل', 'JavaScript', 'تجعل الصفحة تفكّر وتتفاعل: متغيّرات، دوال، DOM، أحداث، ثم تطبيق مهام كامل يعمل في المتصفح.'),
        ('03', 'البرمجة العامة', 'Python', 'تتعلّم المنطق البرمجي نفسه بلغة تُستخدم في السكربتات والبيانات والخدمات الخلفية. هنا تبدأ البرمجة الحقيقية.'),
    ]
    path_html = ''.join('''<div class="path-step">
  <div class="path-num">%s</div>
  <h3>%s</h3>
  <div class="meta">%s</div>
  <p>%s</p>
</div>''' % (n, t, m, d) for n, t, m, d in steps)

    sample = '''// مسارك يبدأ من هنا
const track = ["HTML", "CSS", "JS", "Python"];

function nextStep(track) {
  return track[0] + " ← ابدأ";
}

console.log(nextStep(track));'''
    lesson_map = {}
    for c in courses:
        for i, l in enumerate(c['lessons'], 1):
            lesson_map['%s-%02d' % (c['id'], i)] = {'title': l['title'], 'href': 'lessons/%s/%02d.html' % (c['id'], i)}
    out = head('%s — %s' % (SITE['name'], SITE['tagline']), SITE['desc'], '', 'home') + header('', '') + '''
<main>
  <section class="hero">
    <div class="wrap">
      <div>
        <span class="eyebrow"><span class="dot"></span> 24 درسًا · 3 دورات · من الصفر</span>
        <h1 class="display">تعلّم البرمجة <em>بالطريقة التي يعمل بها المطوّرون</em></h1>
        <p class="lead">مسار عربي متكامل: HTML و CSS، ثم JavaScript، ثم Python. شرح مكتوب بعناية، كود حقيقي تنسخه وتجرّبه، تمارين، واختبار قصير في نهاية كل درس. تقدّمك محفوظ في متصفحك — بلا حساب ولا تسجيل.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="lessons/html-css/01.html">ابدأ من الدرس الأول %s</a>
          <a class="btn btn-ghost" href="#path">شاهد المسار كاملًا</a>
        </div>
        <div class="hero-stats">
          <div><b>24</b><span>درسًا مكتوبًا</span></div>
          <div><b>3</b><span>دورات متتابعة</span></div>
          <div><b>{HOURS}</b><span>ساعات تعلّم</span></div>
          <div><b>0</b><span>حسابات أو تسجيل</span></div>
        </div>
      </div>
      <div>
        <div class="codewin">
          <div class="codewin-bar"><i></i><i></i><i></i><span>lesson-01.js</span></div>
          <pre>%s</pre>
        </div>
        <div class="float-card">
          <div class="row"><span>تقدّمك في المسار</span><span data-count>0 من 24</span></div>
          <div class="bar" data-progress="html-css"><i></i></div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px">
            <b>HTML و CSS</b><a href="courses/html-css.html" style="font-size:12.5px;color:var(--accent)">افتح الدورة</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="continueSection">
    <div class="wrap">
      <div class="continue" id="continueCard" data-first="lessons/html-css/01.html" style="display:none">
        <div class="ring" style="--p:0"><span>0%%</span></div>
        <div class="txt">
          <span>أكمل من حيث توقفت</span>
          <b data-continue-title>الدرس الأول</b>
          <small data-continue-sub>تقدّمك محفوظ في هذا المتصفح، ويعود كما تركته.</small>
        </div>
        <a class="btn btn-primary btn-sm" href="lessons/html-css/01.html">متابعة الدرس %s</a>
      </div>
    </div>
  </section>

  <section class="band" id="path">
    <div class="wrap">
      <div class="sec-head">
        <div class="kicker">المسار</div>
        <h2>ثلاث دورات، بترتيب واحد واضح</h2>
        <p>الترتيب مقصود: كل دورة تبني على التي قبلها. لا تقفز إلى JavaScript قبل أن تفهم الصفحة، ولا إلى Python قبل أن تعرف كيف يفكّر الكود.</p>
      </div>
      <div class="path">%s</div>
    </div>
  </section>

  <section class="band" id="courses">
    <div class="wrap">
      <div class="sec-head">
        <div class="kicker">الدورات</div>
        <h2>ابدأ بالدورة التي تناسب مكانك</h2>
        <p>ثمانية دروس مكتوبة في كل دورة، لا قوائم عناوين فارغة. كل درس: شرح، أمثلة، تمارين، واختبار.</p>
      </div>
      <div class="cards">%s</div>
    </div>
  </section>

  <section class="band" id="how">
    <div class="wrap">
      <div class="sec-head">
        <div class="kicker">كيف يعمل</div>
        <h2>مبني لتفهم، لا لتحفظ</h2>
      </div>
      <div class="feats">
        <div class="feat"><span class="ic">%s</span><div><h4>شرح مكتوب بهدوء</h4><p>كل مفهوم يشرح لماذا وُجد قبل كيف يُكتب، مع أمثلة من كود حقيقي ستكتبه فعلًا.</p></div></div>
        <div class="feat"><span class="ic">%s</span><div><h4>كود تنسخه وتجرّبه</h4><p>كل مثال فيه زر نسخ، وتلوين للأكواد يجعله مقروءًا. لا صور للكود ولا لقطات شاشة.</p></div></div>
        <div class="feat"><span class="ic">%s</span><div><h4>تتعلّم بالتنفيذ لا بالقراءة</h4><p>كل درس فيه أربعة تمارين بين الشرح: سؤال فهم، فراغ في كود، ترتيب سطور، ثم كود تكتبه ويعمل فعلًا. كل إجابة تُصحَّح فورًا ويُشرح لماذا.</p></div></div>
        <div class="feat"><span class="ic">%s</span><div><h4>تقدّمك محفوظ ويعمل على جوالك</h4><p>يُحفظ تقدّمك في متصفح جهازك، فتعود لتكمل من الدرس الذي توقفت عنده بضغطة واحدة.</p></div></div>
      </div>
    </div>
  </section>
</main>
''' % (ICON['arrow'], highlight(sample, 'js'), ICON['arrow'], path_html, ''.join(cards),
       ICON['book'], ICON['code'], ICON['target'], ICON['save']) + footer('')
    return out.replace('{HOURS}', str(sum(sum(l['minutes'] for l in c['lessons']) for c in courses) // 60))

def load_lessons(cid):
    out = []
    base = os.path.join(ROOT, 'content')
    files = sorted(f for f in os.listdir(base) if f.startswith(cid + '-') and f.endswith('.py'))
    for f in files:
        spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(base, f))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out.extend(mod.LESSONS)
    return out

def main():
    courses = []
    for meta in COURSE_META:
        c = dict(meta)
        c['lessons'] = load_lessons(c['id'])
        courses.append(c)
    global DATA_JS
    lm = {}
    for c in courses:
        for i, l in enumerate(c['lessons'], 1):
            lm['%s-%02d' % (c['id'], i)] = {'title': l['title'], 'href': 'lessons/%s/%02d.html' % (c['id'], i)}
    cs = [{'id': c['id'], 'title': c['title'], 'lessons': ['%s-%02d' % (c['id'], i) for i in range(1, len(c['lessons']) + 1)]} for c in courses]
    DATA_JS = '<script>window.__LESSONS__ = %s; window.__COURSES__ = %s;</script>' % (json.dumps(lm, ensure_ascii=False), json.dumps(cs, ensure_ascii=False))
    os.makedirs(os.path.join(ROOT, 'courses'), exist_ok=True)
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_page(courses))
    for c in courses:
        with open(os.path.join(ROOT, 'courses', c['id'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(course_page(c))
        d = os.path.join(ROOT, 'lessons', c['id'])
        os.makedirs(d, exist_ok=True)
        for i, l in enumerate(c['lessons'], 1):
            with open(os.path.join(d, '%02d.html' % i), 'w', encoding='utf-8') as f:
                f.write(lesson_page(c, i, l))
    build_new_pages(courses)
    build_search_index(courses)
    build_pwa(courses)
    n = sum(len(c['lessons']) for c in courses)
    print('built %d courses, %d lessons + 4 platform pages' % (len(courses), n))

COURSE_META = [
    {
        'id': 'html-css', 'icon': 'html', 'icon_label': '</>',
        'title': 'أساسيات الويب: HTML و CSS',
        'en': 'HTML & CSS — the structure and style of the web',
        'level': 'مبتدئ تمامًا', 'tools': 'محرر نصوص + متصفح',
        'desc': 'تبدأ من الصفر: كيف يعمل الويب، ثم تبني صفحات حقيقية بالعناصر والنصوص والصور والنماذج، وتنسّقها بـ CSS حتى تصل إلى تخطيط متجاوب يعمل على الجوال.',
        'card_desc': 'من أول ملف HTML إلى صفحة كاملة متجاوبة. الأساس الذي تقوم عليه كل صفحة على الويب.',
        'outcomes': [
            'تفهم ما يحدث بين المتصفح والخادم عند فتح أي موقع.',
            'تكتب صفحة HTML صحيحة البنية بعنوان ونصوص وروابط وصور.',
            'تبني نماذج إدخال وقوائم وجداول بلا أخطاء شائعة.',
            'تستخدم CSS للمحدّدات والألوان والخطوط والمسافات.',
            'تتحكم في صندوق العنصر وتخطيط الصفحة بـ Flexbox و Grid.',
            'تجعل الصفحة تعمل على الجوال بالـ media queries.',
        ],
    },
    {
        'id': 'javascript', 'icon': 'js', 'icon_label': 'JS',
        'title': 'JavaScript: لغة تفاعل الويب',
        'en': 'JavaScript — variables, functions, the DOM',
        'level': 'بعد HTML و CSS', 'tools': 'المتصفح + console',
        'desc': 'تجعل الصفحة تفكّر: متغيّرات، أنواع، شروط، حلقات، دوال، كائنات، ثم التعامل مع الصفحة والأحداث، وتنتهي بتطبيق مهام كامل يعمل ويحفظ بياناته.',
        'card_desc': 'من أول console.log إلى تطبيق مهام يعمل في المتصفح ويحفظ بياناته.',
        'outcomes': [
            'تكتب JavaScript وتشغّلها وتقرأ أخطاءها في console.',
            'تتعامل مع المتغيّرات والأنواع والتحويل بينها بثقة.',
            'تتحكم في مسار البرنامج بالشروط والحلقات.',
            'تكتب دوالًا نظيفة وتفهم النطاق (scope).',
            'تخزّن البيانات في المصفوفات والكائنات وتعالجها.',
            'تعدّل DOM وتستجيب للأحداث وتبني تطبيقًا كاملًا.',
        ],
    },
    {
        'id': 'python', 'icon': 'py', 'icon_label': 'Py',
        'title': 'Python: البرمجة العامة',
        'en': 'Python — logic, data, files, objects',
        'level': 'متوسط', 'tools': 'Python 3 + محرر',
        'desc': 'لغة تُستخدم في السكربتات والبيانات والخدمات. تتعلّم فيها منطق البرمجة نفسه: أنواع، شروط، حلقات، دوال، ملفات، كائنات، وتنهي بأداة سطر أوامر حقيقية.',
        'card_desc': 'منطق البرمجة الحقيقي بلغة واضحة: بيانات، دوال، ملفات، كائنات، وأداة تعمل من الطرفية.',
        'outcomes': [
            'تثبّت Python وتشغّل ملفاتك من الطرفية.',
            'تتعامل مع النصوص والأرقام والقوائم والقواميس.',
            'تتحكم في التدفق بالشروط والحلقات بلا تعقيد.',
            'تكتب دوالًا وتقسّم برنامجك إلى وحدات.',
            'تقرأ الملفات وتعالج الأخطاء بـ try/except.',
            'تبني كلاسات وأداة سطر أوامر كاملة.',
        ],
    },
]


def simple_page(slug, title, kicker, heading, intro, body, active='', extra_script=''):
    return head('%s | %s' % (title, SITE['name']), intro, '', slug) + header('', active) + """
<main>
  <section class="page-head"><div class="wrap">
    <div class="kicker">%s</div>
    <h1>%s</h1>
    <p>%s</p>
  </div></section>
  <section class="band"><div class="wrap">%s</div></section>
</main>
%s
""" % (kicker, heading, intro, body, extra_script) + footer('')

CHALLENGES = [
    ('01', 'easy', 'بطاقة تعريف', 'اكتب صفحة HTML فيها عنوان باسمك، فقرة تعريف، وصورة مع alt وصفي.', ['عنوان h1 واحد', 'فقرة قصيرة', 'صورة مع alt'], 40, 'html-css'),
    ('02', 'easy', 'ثلاثة أزرار', 'أنشئ ثلاثة أزرار في صف واحد متساوي المسافات باستخدام Flexbox.', ['display:flex', 'gap بدل الهوامش', 'توسيط رأسي'], 40, 'html-css'),
    ('03', 'mid', 'شبكة بطاقات', 'اعرض ست بطاقات في شبكة تتكيف مع عرض الشاشة بلا media queries.', ['grid', 'repeat(auto-fit, minmax())', 'لا يحدث تمرير أفقي على 390px'], 70, 'html-css'),
    ('04', 'mid', 'عدّاد بسيط', 'زر يزيد رقمًا في الصفحة، وزر يصفّره، مع منع النزول تحت الصفر.', ['querySelector', 'addEventListener', 'شرط if'], 70, 'javascript'),
    ('05', 'hard', 'قائمة مهام', 'أضف مهام، اشطبها عند الضغط، واحفظها في localStorage.', ['map لعرض القائمة', 'تفويض الأحداث', 'JSON.stringify'], 120, 'javascript'),
    ('06', 'hard', 'تحليل نصوص', 'سكربت Python يقرأ نصًا ويطبع عدد الكلمات وأكثرها تكرارًا.', ['split', 'قاموس للعدّ', 'sorted'], 120, 'python'),
]
PROJECTS = [
    ('01', 'موقع شخصي', 'صفحة واحدة تعرّف بك: من أنت، ماذا تعرف، وكيف يُتواصل معك. مشروع HTML و CSS كامل.', ['بنية صفحة صحيحة', 'تخطيط متجاوب', 'وضع داكن اختياري', 'يعمل على 390px'], 'html-css', '~3 ساعات'),
    ('02', 'تطبيق مهام', 'تطبيق يعمل في المتصفح: إضافة، إكمال، حذف، وفلترة، مع حفظ دائم للبيانات.', ['DOM وأحداث', 'localStorage', 'فلترة الكل/المكتمل', 'عدّاد مهام'], 'javascript', '~4 ساعات'),
    ('03', 'أداة سطر أوامر', 'أداة Python تدير ملاحظاتك من الطرفية وتخزّنها في JSON مع أوامر add/list/done/remove.', ['معالجة sys.argv', 'قراءة وكتابة ملفات', 'try/except', 'رسائل واضحة'], 'python', '~4 ساعات'),
]

def challenges_page():
    rows = []
    for n, diff, title, brief, reqs, xp, course in CHALLENGES:
        dlab = {'easy': 'سهل', 'mid': 'متوسط', 'hard': 'صعب'}[diff]
        rows.append("""<article class="task" data-task="%s">
  <div class="top"><h3>%s</h3><span class="diff %s">%s</span></div>
  <p>%s</p>
  <ul>%s</ul>
  <div class="meta"><span class="xp-tag">+%d XP</span><span>%s</span>
  <button class="btn btn-ghost btn-sm" type="button" data-task-done="%s" style="margin-inline-start:auto">علّم كمنجز</button></div>
</article>""" % (n, title, diff, dlab, brief, ''.join('<li>%s</li>' % r for r in reqs), xp, course, n))
    body = """<div class="panel daily-panel" style="margin-bottom:22px"><h2>تحدي اليوم</h2><div data-daily></div></div>
<div class="cards2">%s</div>
<p style="margin-top:22px;font-size:13.5px;color:var(--ink-3)">التمارين هنا مفتوحة: تُنجزها في محرّرك أو في <a href="playground.html" style="color:var(--neon)">المختبر</a>، ثم تعلّمها كمنجزة لتأخذ نقاط الخبرة. للتصحيح الآلي جرّب <a href="bugs.html" style="color:var(--neon)">اكتشف الخطأ</a>: كود مكسور، تصلحه، والصفحة تفحص نتيجتك.</p>""" % ''.join(rows)
    return simple_page('challenges', 'تمارين ومسائل', 'challenges / 06', 'تمارين مُقيَّمة بالنقاط', 'ستة تمارين متدرّجة من HTML و CSS إلى Python. كل تمرين له شروط واضحة ونقاط خبرة عند إنجازه.', body, 'challenges')

def projects_page():
    rows = []
    for n, title, brief, crit, course, hours in PROJECTS:
        rows.append("""<article class="task">
  <div class="top"><h3>%s</h3><span class="chip">%s</span></div>
  <p>%s</p>
  <ul>%s</ul>
  <div class="meta"><span>%s</span><span class="xp-tag">+250 XP</span></div>
</article>""" % (title, esc(hours), brief, ''.join('<li>%s</li>' % c for c in crit), esc(course)))
    body = """<div class="cards2">%s</div>
<div class="panel" style="margin-top:22px"><h2>كيف تُنجز مشروعًا</h2>
<ul class="learn-list">
<li>%s اقرأ الشروط واكتبها على ورقة قبل أي سطر كود.</li>
<li>%s ابنِ أصغر نسخة تعمل، ثم أضف التفاصيل.</li>
<li>%s اختبر على 390px وعلى شاشة كبيرة.</li>
<li>%s اقرأ كودك بعد يومين: إن لم تفهمه، أعد كتابته.</li>
</ul></div>""" % (''.join(rows), ICON['check'], ICON['check'], ICON['check'], ICON['check'])
    return simple_page('projects', 'مشاريع كاملة', 'projects / 03', 'ثلاثة مشاريع تبنيها بنفسك', 'مشاريع صغيرة كاملة تُظهر ما تعلّمته: موقع شخصي، تطبيق مهام، وأداة طرفية.', body, 'projects')

def map_page():
    body = """<div id="mapRoot"><p style="color:var(--ink-3)">جارٍ تحميل الخريطة…</p></div>
<div class="map-legend">
  <span><i style="background:var(--neon)"></i>مكتمل</span>
  <span><i style="background:transparent;border:1px solid var(--neon)"></i>الدرس الحالي</span>
  <span><i style="background:var(--line)"></i>لم يُفتح بعد</span>
</div>"""
    return simple_page('map', 'خريطة التعلّم', 'map / 24 nodes', 'مسارك كاملًا في شاشة واحدة', 'كل درس عقدة على المسار: المكتمل مضيء، والحالي ينبض، وما بعده ينتظر. اضغط أي عقدة لتفتح الدرس.', body, 'map')

def dashboard_page():
    body = """<div class="stats" id="dashStats"></div>
<div class="levelbar" id="dashLevel"></div>
<div class="dash-grid">
  <div>
    <div class="panel daily-panel"><h2>تحدي اليوم</h2><div data-daily></div></div>
    <div class="panel"><h2>تقدّمك في الدورات</h2><div id="dashCourses"></div></div>
    <div class="panel"><h2>الشارات</h2><div class="badges" id="dashBadges"></div></div>
  </div>
  <div>
    <div class="panel"><h2>ملاحظاتي</h2><div id="dashNotes" style="font-size:14px;color:var(--ink-2)"></div></div>
    <div class="panel"><h2>البيانات</h2>
      <p style="font-size:13.5px;color:var(--ink-2);margin-bottom:12px">كل شيء محفوظ في متصفحك. صدّر نسخة قبل تغيير الجهاز.</p>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-ghost btn-sm" type="button" id="exportData">تصدير JSON</button>
        <label class="btn btn-ghost btn-sm" style="cursor:pointer">استيراد<input type="file" id="importData" accept="application/json" hidden></label>
        <button class="btn btn-ghost btn-sm" type="button" id="resetData">تصفير</button>
      </div>
    </div>
    <div class="panel"><h2>شهادة إتمام</h2>
      <p style="font-size:13.5px;color:var(--ink-2);margin-bottom:10px">تُملأ تلقائيًا باسمك ومستواك، وتُطبع من المتصفح.</p>
      <input id="certName" placeholder="اسمك كما تريده على الشهادة" style="width:100%;padding:10px 12px;border-radius:8px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink);font-family:inherit;margin-bottom:10px">
      <a class="btn btn-primary btn-sm" href="certificate.html">افتح الشهادة</a>
    </div>
  </div>
</div>"""
    return simple_page('dashboard', 'لوحة التقدّم', 'dashboard / profile', 'لوحة التقدّم', 'نقاط الخبرة، المستوى، السلسلة اليومية، الشارات، وملاحظاتك — كل ما بنيته حتى الآن في مكان واحد.', body, 'dashboard')

def certificate_page():
    body = """<div id="cert" style="background:var(--surface);border:1px solid var(--accent-line);border-radius:14px;padding:34px;max-width:760px;margin:0 auto;text-align:center">
  <div style="font-family:var(--font-mono);font-size:10.5px;letter-spacing:.2em;color:var(--neon);text-transform:uppercase">midad / certificate of completion</div>
  <h2 style="margin:18px 0 6px;font-size:26px">شهادة إتمام مسار</h2>
  <p style="color:var(--ink-3);font-size:13.5px">تشهد هذه الشهادة أن</p>
  <div id="certNameOut" style="font-size:24px;font-weight:700;margin:10px 0 14px">—</div>
  <p id="certBody" style="color:var(--ink-2);font-size:14.5px;line-height:1.9;max-width:46ch;margin:0 auto">أكمل مسار تعلّم البرمجة على منصة مِداد.</p>
  <div style="display:flex;gap:26px;justify-content:center;margin-top:22px;font-family:var(--font-mono);font-size:11px;color:var(--ink-3)">
    <span>LEVEL <b id="certLevel" style="color:var(--ink)">—</b></span>
    <span>XP <b id="certXp" style="color:var(--ink)">0</b></span>
    <span id="certDate"></span>
  </div>
  <div style="margin-top:22px;font-family:var(--font-mono);font-size:10px;color:var(--ink-3)">midad — تعلّم البرمجة بالعربي</div>
</div>
<div style="display:flex;gap:10px;justify-content:center;margin-top:18px;flex-wrap:wrap">
  <button class="btn btn-primary btn-sm" type="button" onclick="window.print()">طباعة / حفظ PDF</button>
  <a class="btn btn-ghost btn-sm" href="dashboard.html">عودة للوحة</a>
</div>
<style>@media print{.site-header,.site-footer,#boot,.no-print{display:none!important}body{background:#fff;color:#000}#cert{border-color:#000}}</style>"""
    return simple_page('certificate', 'شهادة إتمام', 'certificate / print', 'شهادة إتمام', 'تُملأ من بياناتك المحلية. اكتب اسمك في لوحة التقدّم ثم اطبعها.', body, 'dashboard')

def playground_page():
    body = '''<div class="pg">
  <div class="pg-pane"><label>HTML</label><textarea id="pgHtml" spellcheck="false">&lt;h1&gt;مرحبًا&lt;/h1&gt;
&lt;p class="card"&gt;اكتب هنا وشاهد النتيجة.&lt;/p&gt;
&lt;button&gt;زر&lt;/button&gt;</textarea></div>
  <div class="pg-pane"><label>CSS</label><textarea id="pgCss" spellcheck="false">body{font-family:system-ui,sans-serif;padding:16px}
.card{background:#f4f7f3;border:1px solid #dde6df;border-radius:10px;padding:14px}
button{background:#00b87a;color:#fff;border:0;border-radius:8px;padding:8px 14px}</textarea></div>
  <div class="pg-pane"><label>JavaScript</label><textarea id="pgJs" spellcheck="false">console.log("جاهز");</textarea></div>
  <div class="pg-out"><div class="pg-head"><span>preview</span><span class="pg-actions"><button class="btn btn-primary btn-sm" type="button" id="pgRun">▶ تشغيل</button><button class="btn btn-ghost btn-sm" type="button" id="pgSave">حفظ المقطع</button></span></div><div id="pgPreview"></div><pre id="pgLog" class="pg-log"></pre></div>
</div>
<div class="panel" style="margin-top:18px"><h2>المقاطع المحفوظة</h2><div id="pgSnippets" style="font-size:14px;color:var(--ink-2)">لا مقاطع محفوظة بعد.</div></div>'''
    return simple_page('playground', 'المختبر', 'playground / sandbox', 'مختبر الكود', 'ثلاثة ألواح: HTML و CSS و JavaScript، ومعاينة حيّة. جرّب، احفظ المقاطع، وارجع إليها لاحقًا.', body, 'playground')

def terminal_page():
    body = '''<div class="term" id="termWin">
  <div class="term-head"><span class="dots"><i></i><i></i><i></i></span><span>midad — zsh</span></div>
  <div class="term-body" id="termBody"><div id="termOut"></div>
    <div class="term-line"><span class="ps1">midad@platform</span><span class="ps1b">:~$</span><input id="termIn" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="أمر"><span class="blink"></span></div>
  </div>
</div>
<p style="margin-top:14px;font-size:13px;color:var(--ink-3)">اكتب <code style="color:var(--neon)">help</code> لرؤية الأوامر. الأسهم أعلى/أسفل للتاريخ.</p>'''
    return simple_page('terminal', 'الطرفية', 'terminal / shell', 'الطرفية', 'طرفية تعمل في المتصفح: أوامر حقيقية على بيانات الموقع، وتاريخ أوامر، ومؤشر وامض.', body, 'terminal')

GLOSSARY = [
    ('HTML', 'لغة توصيف تبني بنية الصفحة: عناصر ووسوم وسمات. ليست لغة برمجة.'),
    ('CSS', 'لغة تنسيق تتحكم في الشكل: الألوان والخطوط والمسافات والتخطيط.'),
    ('JavaScript', 'لغة البرمجة الوحيدة التي تعمل أصلًا في كل المتصفحات. تضيف السلوك.'),
    ('DOM', 'شجرة العناصر التي يبنيها المتصفح من HTML، وهي ما تعدّله JavaScript.'),
    ('المحدد (selector)', 'نمط يختار عناصر HTML ليطبّق عليها قاعدة CSS.'),
    ('التتالي (cascade)', 'قواعد تحديد أي قاعدة CSS تفوز عند التعارض: الأولوية ثم الترتيب.'),
    ('Box model', 'كل عنصر مستطيل: محتوى + حشوة + إطار + هامش.'),
    ('Flexbox', 'تخطيط في اتجاه واحد: صف أو عمود، مع توزيع المسافات.'),
    ('Grid', 'تخطيط شبكي بصفوف وأعمدة في وقت واحد.'),
    ('Media query', 'شرط يطبّق CSS عند عرض شاشة معين.'),
    ('متغيّر', 'اسم يشير إلى قيمة في الذاكرة.'),
    ('نطاق (scope)', 'المكان الذي يعيش فيه المتغيّر ويُرى منه.'),
    ('دالة', 'قطعة كود لها اسم، تأخذ مدخلات وترجع نتيجة.'),
    ('مصفوفة (array)', 'قائمة مرتّبة من القيم، والعد يبدأ من صفر.'),
    ('كائن (object)', 'مجموعة مفاتيح وقيم تمثّل شيئًا له صفات.'),
    ('JSON', 'صيغة نصية لتبادل البيانات بين المتصفح والخادم.'),
    ('حدث (event)', 'ما يفعله المستخدم: ضغط، كتابة، إرسال.'),
    ('API', 'واجهة برمجية: طريقة موحّدة يطلب بها برنامج بيانات من آخر.'),
    ('وعد (Promise)', 'قيمة ستصل لاحقًا: نتيجة عملية غير متزامنة.'),
    ('غير متزامن (async)', 'كود يبدأ الآن وينتهي لاحقًا دون تجميد الصفحة.'),
    ('استثناء (exception)', 'خطأ وقت التشغيل، يُعالج بـ try/except أو try/catch.'),
    ('Git', 'نظام إصدارات يحفظ تاريخ تغييراتك ويسمح بالرجوع.'),
    ('CLI', 'واجهة سطر الأوامر: تكتب أوامر نصية بدل الضغط على أزرار.'),
    ('localStorage', 'تخزين دائم في المتصفح، نصي فقط، ويبقى بعد الإغلاق.'),
]

def glossary_page():
    rows = ''.join('<div class="term-row"><b>%s</b><span>%s</span></div>' % (t, d) for t, d in GLOSSARY)
    return simple_page('glossary', 'المصطلحات', 'glossary / 24', 'المصطلحات التي ستقابلها', 'كل مصطلح بشرح سطرين، بالعربية وبالاسم الإنجليزي الذي ستراه في التوثيق.', '<div class="gloss">%s</div>' % rows, 'glossary')

INTERVIEW = [
    ('ما الفرق بين == و === في JavaScript؟', '== يقارن بعد تحويل النوع، و=== يقارن النوع والقيمة معًا. استخدم === دائمًا لتجنّب مفاجآت مثل 0 == "".'),
    ('ما هو DOM ولماذا نتعامل معه؟', 'تمثيل شجري للصفحة يبنيه المتصفح من HTML؛ JavaScript تعدّله فيتغيّر ما يراه المستخدم دون إعادة تحميل.'),
    ('ما الفرق بين let و const و var؟', 'let متغيّر بكتلة، وconst لا يُعاد إسناده، وvar قديم بنطاق دالة وسلوك رفع مربك.'),
    ('ما هو box model؟', 'محتوى + padding + border + margin. مع box-sizing:border-box يصبح العرض شاملًا للحشوة والإطار.'),
    ('متى تستخدم Flexbox ومتى Grid؟', 'Flexbox لاتجاه واحد (شريط، صف أزرار)، وGrid لشبكة بصفوف وأعمدة.'),
    ('ما الفرق بين null و undefined؟', 'undefined تعني لم تُحدَّد قيمة، وnull قيمة فارغة متعمّدة.'),
    ('ما هي الدالة السهمية وما فرقها؟', 'صيغة أقصر للدوال، ولا تصنع this خاصًا بها.'),
    ('ما هو JSON؟', 'صيغة نصية لتمثيل البيانات، تُستخدم لتبادلها بين الأنظمة.'),
    ('ما معنى غير متزامن؟', 'عملية تبدأ الآن وتنتهي لاحقًا (شبكة، ملفات) دون تجميد بقية الكود.'),
    ('ما الفرق بين المصفوفة والكائن؟', 'المصفوفة قائمة مرتّبة بفهرس رقمي، والكائن مفاتيح مسمّاة.'),
    ('ما هي try/except؟', 'طريقة لالتقاط الأخطاء المتوقعة ومعالجتها بدل انهيار البرنامج.'),
    ('ما هو Git ولماذا تحتاجه؟', 'نظام إصدارات يحفظ تاريخ مشروعك، فتستطيع الرجوع والمقارنة والعمل مع غيرك.'),
    ('ما الفرق بين margin و padding؟', 'الحشوة داخل الإطار، والهامش مسافة خارجية بين العنصر وجيرانه.'),
    ('كيف تجعل الصفحة متجاوبة؟', 'viewport، ووحدات نسبية، وmedia queries عند نقاط الانكسار، وتصميم يبدأ من الجوال.'),
    ('ما هو الـ API؟', 'عقد بين برنامجين: تطلب بيانات بصيغة متفق عليها فترجع لك.'),
]

def interview_page():
    rows = ''.join('<details class="qa"><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in INTERVIEW)
    return simple_page('interview', 'أسئلة المقابلات', 'interview / 15', 'أسئلة تُسأل فعلًا', 'خمسة عشر سؤالًا أساسيًا في مقابلات المبتدئين، بإجابات قصيرة تصلح أن تُقال بصوتك.', '<div class="qa-list">%s</div>' % rows, 'interview')

def bugs_page():
    body = """<div class="bugbar">
  <span><b>8</b> أكواد مكسورة</span><span>أصلح الكود ثم اضغط «افحص الحل»</span><span>+40 إلى +60 XP لكل تمرين</span>
</div>
<div id="bugRoot"><p style="color:var(--ink-3)">جارٍ التحميل…</p></div>
<div class="panel" style="margin-top:22px"><h2>كيف يعمل الفحص</h2>
<ul class="learn-list">
<li>%s الفحص يشغّل كود JavaScript فعليًا في متصفحك ويتحقق من الناتج، أو يقرأ HTML و CSS و Python نصيًا. لا يرسل شيئًا لأي مكان.</li>
<li>%s لا يوجد عقاب على المحاولات: جرّب كما تشاء، والتلميح متاح متى أردت.</li>
<li>%s كل تمرين يُحسب مرة واحدة في نقاط الخبرة، ويبقى محلولًا بعد إغلاق الصفحة.</li>
</ul></div>""" % (ICON['check'], ICON['check'], ICON['check'])
    return simple_page('bugs', 'اكتشف الخطأ', 'debug / 08 bugs', 'اكتشف الخطأ وأصلحه', 'ثمانية أكواد بها خطأ واحد في كل واحد: وسم ناقص، محدد خاطئ، شرط لا يعمل، حلقة تتجاوز الحدود. أصلحها والفحص يخبرك.', body, 'bugs')


def build_search_index(courses):
    idx = []
    for c in courses:
        for i, l in enumerate(c['lessons'], 1):
            body = render_body(l['body'])
            heads = [(m.group(1), re.sub(r'<[^>]+>', '', m.group(2))) for m in re.finditer(r'<h2 id="(s\d+)">(.*?)</h2>', body)]
            text = re.sub(r'<pre.*?</pre>', ' ', body, flags=re.S)
            text = re.sub(r'<[^>]+>', ' ', text)
            text = re.sub(r'\s+', ' ', text).strip()
            idx.append({'id': '%s-%02d' % (c['id'], i), 'title': l['title'], 'course': c['title'],
                        'href': 'lessons/%s/%02d.html' % (c['id'], i),
                        'heads': [{'id': h, 'text': t} for h, t in heads], 'text': text[:2600]})
    with open(os.path.join(ROOT, 'search.json'), 'w', encoding='utf-8') as f:
        json.dump(idx, f, ensure_ascii=False)

def build_pwa(courses):
    pages = ['index.html', 'map.html', 'dashboard.html', 'challenges.html', 'projects.html',
             'certificate.html', 'playground.html', 'terminal.html', 'glossary.html', 'interview.html',
             'search.json', 'assets/css/style.css', 'assets/js/app.js', 'assets/js/platform.js',
             'assets/js/editor.js', 'assets/js/features.js', 'assets/js/extras.js', 'assets/js/steps.js', 'bugs.html', 'assets/favicon.svg', 'assets/fonts/fonts.css']
    for c in courses:
        pages.append('courses/%s.html' % c['id'])
        for i in range(1, len(c['lessons']) + 1):
            pages.append('lessons/%s/%02d.html' % (c['id'], i))
    import glob
    for f in glob.glob(os.path.join(ROOT, 'assets', 'fonts', '*.woff2')):
        pages.append('assets/fonts/' + os.path.basename(f))
    manifest = {
        'name': 'مِداد — تعلّم البرمجة', 'short_name': 'مِداد', 'lang': 'ar', 'dir': 'rtl',
        'start_url': './index.html', 'scope': './', 'display': 'standalone',
        'background_color': '#05070A', 'theme_color': '#05070A',
        'description': 'مسار عربي لتعلّم البرمجة: HTML و CSS، ثم JavaScript، ثم Python.',
        'icons': [
            {'src': 'assets/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml', 'purpose': 'any maskable'},
        ],
    }
    with open(os.path.join(ROOT, 'manifest.webmanifest'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    sw = """/* مِداد — service worker */
const CACHE = 'midad-v1';
const FILES = %s;
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(res => {
    const copy = res.clone();
    caches.open(CACHE).then(c => c.put(e.request, copy)).catch(() => {});
    return res;
  }).catch(() => caches.match('index.html'))));
});
""" % json.dumps(pages, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8') as f:
        f.write(sw)

def build_new_pages(courses):
    for name, fn in (('challenges.html', challenges_page), ('projects.html', projects_page),
                     ('map.html', map_page), ('dashboard.html', dashboard_page), ('certificate.html', certificate_page),
                     ('playground.html', playground_page), ('terminal.html', terminal_page),
                     ('glossary.html', glossary_page), ('interview.html', interview_page), ('bugs.html', bugs_page)):
        with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
            f.write(fn())

if __name__ == '__main__':
    main()
