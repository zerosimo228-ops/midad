# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'Flexbox و Grid: تخطيط الصفحة',
 'summary': 'الأداتان اللتان أنهتا عصر الطفو والحسابات اليدوية: صفوف وأعمدة مرنة، وشبكات دقيقة، ومسافات لا تُحسب يدويًا.',
 'minutes': 22,
 'body': '''
<p>قبل 2017 كان تخطيط الصفحات يُبنى بحيل. اليوم لديك أداتان رسميتان: <strong>Flexbox</strong> لصف واحد أو عمود واحد، و<strong>Grid</strong> لشبكة من صفوف وأعمدة. تعلّمهما مرة، تستخدمهما في كل مشروع.</p>

<h2>Flexbox: توزيع عناصر في اتجاه واحد</h2>
<p>تضع <code>display: flex</code> على <em>الأب</em>، فيصبح أبناؤه عناصر مرنة. المحور الرئيسي هو اتجاه الترتيب (أفقي افتراضيًا)، والمحور المتقاطع عمودي عليه.</p>
[[code:css
.nav {
  display: flex;
  align-items: center;      /* توسيط رأسي */
  justify-content: space-between; /* توزيع أفقي */
  gap: 16px;                /* مسافة بين العناصر */
  padding: 12px 20px;
}

.nav .links {
  display: flex;
  gap: 20px;
  list-style: none;
  margin: 0;
  padding: 0;
}
]]
<ul>
  <li><code>justify-content</code>: <code>flex-start</code>، <code>center</code>، <code>space-between</code>، <code>space-around</code>.</li>
  <li><code>align-items</code>: <code>stretch</code> (الافتراضي)، <code>center</code>، <code>flex-start</code>.</li>
  <li><code>gap</code> يوزّع المسافات بلا هوامش متصادمة. استخدمه دائمًا بدل <code>margin</code> بين العناصر.</li>
  <li><code>flex-wrap: wrap</code> يسمح بالانتقال لسطر جديد عندما تضيق المساحة.</li>
</ul>

<h2>flex: 1 والفكرة التي تحلّ كل شيء</h2>
[[code:css
.split {
  display: flex;
  gap: 32px;
}
.split .main { flex: 1; }        /* يأخذ ما تبقى */
.split .side { flex: 0 0 280px; } /* عرض ثابت لا يتمدد */
]]
<p><code>flex: 1</code> يعني: املأ المساحة المتبقية. هذا هو سرّ الأعمدة المتجاوبة: عمود جانبي ثابت، ومحتوى يأخذ الباقي، دون أي حساب.</p>

<h2>Grid: شبكة حقيقية</h2>
<p>Grid للأبعاد الاثنين معًا: صفوف وأعمدة في وقت واحد. وهي الأداة الصحيحة لشبكة بطاقات.</p>
[[code:css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
}
]]
<p>هذا السطر يستحق أن تحفظه: «كرّر أعمدة بعرض 260px على الأقل، واملأ الفراغ». النتيجة: ثلاث بطاقات على الشاشة الكبيرة، اثنتان على الجهاز اللوحي، واحدة على الجوال — بلا أي media query.</p>
[[code:css
.layout {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: 40px;
  align-items: start;
}

.hero {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr; /* نسبة بين العمودين */
  gap: 48px;
  align-items: center;
}
]]

<h2>أيّهما أستخدم؟</h2>
<ul>
  <li>شريط تنقّل، أزرار في صف، بطاقة فيها أيقونة ونص، توسيط عنصر في منتصف الشاشة ← <strong>Flexbox</strong>.</li>
  <li>شبكة بطاقات، تخطيط صفحة بأعمدة، معرض صور ← <strong>Grid</strong>.</li>
  <li>ويمكن جمعهما: Grid للصفحة، وFlex داخل كل بطاقة.</li>
</ul>
<div class="callout tip"><span class="ic">i</span><div><b>لا تنسَ المحور</b><p>إذا لم يعمل <code>justify-content</code> كما تتوقع، فأنت غالبًا تريد <code>align-items</code>. ارسم المحورين على ورقة مرة واحدة، ولن تخطئ بعدها.</p></div></div>

<h2>توسيط كامل في ثلاثة أسطر</h2>
[[code:css
.hero {
  min-height: 70vh;
  display: grid;
  place-items: center;  /* توسيط أفقي ورأسي */
  text-align: center;
}
]]
''',
 'exercises': [
   '<b>شريط تنقّل:</b> ابنِ <code>header</code> فيه شعار على اليمين وثلاثة روابط على اليسار باستخدام Flexbox و<code>gap</code>، ثم أضف <code>flex-wrap</code> وصغّر النافذة.',
   '<b>شبكة بطاقات:</b> أنشئ ست بطاقات في Grid بـ <code>repeat(auto-fit, minmax(260px, 1fr))</code>. صغّر النافذة تدريجيًا ولاحظ عدد الأعمدة يتغيّر وحده.',
   '<b>تخطيط بمقال:</b> ابنِ صفحة بعمود جانبي 280px ومحتوى مرن، ثم بدّل بين Grid وFlexbox ولاحظ الفرق في السلوك عند التصغير.',
 ],
 'quiz': [
   {'q': 'على أي عنصر نضع display: flex؟', 'options': ['على كل ابن', 'على الأب فقط', 'على الأب والأبناء', 'على body دائمًا'], 'correct': 1, 'explain': 'الأب يصبح حاوية مرنة، وأبناؤه المباشرون هم العناصر المرنة.'},
   {'q': 'ما وظيفة gap في Flexbox أو Grid؟', 'options': ['يضيف حشوة داخلية', 'يضيف مسافة بين العناصر بلا هوامش', 'يوسّط العناصر', 'يجعل العناصر دائرية'], 'correct': 1, 'explain': 'gap يضع المسافة بين العناصر مباشرة، فلا تصطدم الهوامش ولا تحتاج حيلًا.'},
   {'q': 'ماذا يفعل repeat(auto-fit, minmax(260px, 1fr))؟', 'options': ['يثبّت ثلاثة أعمدة', 'يضيف أعمدة تلقائيًا بعرض 260px على الأقل حسب المساحة', 'يجعل كل الأعمدة 260px', 'يمنع الالتفاف'], 'correct': 1, 'explain': 'هذا النمط يجعل الشبكة متجاوبة تلقائيًا: عدد الأعمدة يتحدد بعرض الشاشة.'},
 ],
},
{
 'title': 'التصميم المتجاوب ومشروع كامل',
 'summary': 'من الجوال أولًا، الـ media queries، وحدات مرنة، ثم نبني معًا صفحة هبوط كاملة من الصفر تعمل على شاشة 390px وعلى الشاشة الكبيرة.',
 'minutes': 24,
 'body': '''
<p>أكثر من نصف زوار أي موقع يستخدمون الجوال. التصميم المتجاوب ليس «نسخة ثانية» من الموقع، بل تصميم واحد يتمدد ويضيق بذكاء. الطريقة الحديثة: ابدأ بالجوال، ثم كبّر.</p>

<h2>الأساس: viewport ووحدات مرنة</h2>
<p>بدون سطر viewport في <code>head</code> سيعرض الجوال صفحتك مصغّرة كصورة. هذا السطر أول ما تكتبه:</p>
[[code:html
<meta name="viewport" content="width=device-width, initial-scale=1">
]]
<p>وبعده، استخدم وحدات نسبية في الأساس: <code>%</code> للعروض، <code>rem</code> للمسافات، و<code>clamp()</code> للأحجام التي تكبر مع الشاشة:</p>
[[code:css
h1 {
  /* لا يقل عن 28px، ولا يزيد عن 52px، ويتمدد بينهما */
  font-size: clamp(1.75rem, 4vw, 3.25rem);
  line-height: 1.2;
}
]]
<p><code>clamp(الأدنى, المفضّل, الأعلى)</code> تغني عن عشرات الأسطر، وتُستخدم كثيرًا في العناوين والمسافات.</p>

<h2>media queries: تعديل عند نقطة محددة</h2>
[[code:css
/* الأساس: جوال */
.layout {
  display: grid;
  grid-template-columns: 1fr;
  gap: 20px;
}

/* شاشة أوسع: عمود جانبي */
@media (min-width: 900px) {
  .layout {
    grid-template-columns: 280px 1fr;
    gap: 40px;
  }
}

/* تفاصيل صغيرة */
@media (max-width: 640px) {
  .hide-on-phone { display: none; }
  .wrap { padding-inline: 16px; }
}
]]
<p>نقاط التوقف لا تُختار عشوائيًا: اخترها عندما <em>ينكسر</em> تصميمك، لا عندما يقول لك أحدهم 768px. جرّب 390px، 480px، 768px، 1024px، ثم عدّل عند الحاجة فقط.</p>

<h2>قائمة الجوال</h2>
<p>أشهر مشكلة عملية: شريط تنقّل طويل على شاشة صغيرة. أبسط حل بلا JavaScript: أخفِ الروابط الثانوية وأبقِ زر «ابدأ»:</p>
[[code:css
.nav a:not(.primary) { display: none; }

@media (min-width: 720px) {
  .nav a:not(.primary) { display: inline-block; }
}
]]
<p>والحل الكامل لاحقًا: زر قائمة يفتح ويسدّ بـ JavaScript. الآن نتعلم CSS.</p>

<h2>مشروع: صفحة هبوط كاملة</h2>
<p>هذا كود صفحة حقيقية: رأس، واجهة، شبكة بطاقات، تذييل. انسخه في ملفين وشاهده يعمل، ثم غيّر الألوان والنصوص لتصبح صفحتك.</p>
[[code:html index.html
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>استوديو نور</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="top">
    <div class="wrap row">
      <strong class="logo">استوديو نور</strong>
      <nav class="links">
        <a href="#work">أعمالنا</a>
        <a href="#services">الخدمات</a>
        <a class="btn" href="#contact">تواصل</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="wrap">
        <h1>نصمّم مواقع تُقرأ بسهولة وتُستخدم بلا شرح.</h1>
        <p>استوديو صغير يهتم بالتفاصيل: الخط، المسافة، والسرعة.</p>
        <a class="btn" href="#contact">ابدأ مشروعك</a>
      </div>
    </section>

    <section id="services" class="wrap">
      <h2>ما نقدّمه</h2>
      <div class="cards">
        <article class="card"><h3>تصميم واجهات</h3><p>هوية بصرية وتخطيط واضح.</p></article>
        <article class="card"><h3>تطوير واجهات</h3><p>HTML و CSS نظيف وسريع.</p></article>
        <article class="card"><h3>تحسين الأداء</h3><p>صفحات أخف وتجربة أسرع.</p></article>
      </div>
    </section>
  </main>

  <footer class="wrap"><small>© 2026 استوديو نور</small></footer>
</body>
</html>
]]
[[code:css style.css
:root {
  --ink: #14181d;
  --muted: #5c6672;
  --paper: #fbfaf7;
  --brand: #1f4fd8;
  --line: #e5e2db;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "IBM Plex Sans Arabic", "Segoe UI", system-ui, sans-serif;
  color: var(--ink);
  background: var(--paper);
  line-height: 1.8;
}
.wrap { max-width: 1040px; margin-inline: auto; padding-inline: 20px; }
.row { display: flex; align-items: center; justify-content: space-between; gap: 16px; }

.top { border-bottom: 1px solid var(--line); padding: 14px 0; position: sticky; top: 0; background: var(--paper); }
.logo { font-size: 1.1rem; }
.links { display: flex; align-items: center; gap: 18px; }
.links a { color: var(--muted); text-decoration: none; font-size: 0.95rem; }
.links a:hover { color: var(--ink); }

.btn {
  display: inline-block; background: var(--brand); color: #fff;
  padding: 10px 20px; border-radius: 10px; text-decoration: none;
  font-weight: 600; font-size: 0.95rem;
}

.hero { padding: 64px 0 56px; }
.hero h1 { font-size: clamp(1.8rem, 5vw, 3rem); line-height: 1.25; margin: 0 0 16px; letter-spacing: -0.02em; }
.hero p { color: var(--muted); max-width: 46ch; margin: 0 0 24px; }

.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 18px; margin-bottom: 56px; }
.card { background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 22px; }
.card h3 { margin: 0 0 6px; font-size: 1.05rem; }
.card p { margin: 0; color: var(--muted); font-size: 0.95rem; }

footer { padding: 24px 0 40px; color: var(--muted); border-top: 1px solid var(--line); }

@media (max-width: 560px) {
  .links a:not(.btn) { display: none; }
  .hero { padding: 44px 0 36px; }
}
]]
<div class="callout tip"><span class="ic">i</span><div><b>اختبره على جوالك فعلًا</b><p>شغّل خادمًا محليًا بأمر <code>python3 -m http.server</code> في مجلد المشروع، ثم افتح عنوان جهازك مع رقم المنفذ من جوالك على نفس الشبكة. هذه أقرب تجربة للحقيقة.</p></div></div>
''',
 'exercises': [
   '<b>اكسر تصميمك:</b> افتح صفحة المشروع، ثم أدوات المطوّر (F12) واختر وضع الجهاز بعرض 390px. صوّر ما ينكسر وأصلحه.',
   '<b>clamp:</b> استبدل حجم عنوانك الرئيسي بـ <code>clamp()</code>، ثم غيّر عرض النافذة من 320px إلى 1400px ولاحظ أنه يتمدد بلا قفزات.',
   '<b>مشروعك:</b> غيّر نصوص وألوان صفحة الهبوط لتصبح صفحة عنك (اسمك، ما تعرفه، طريقة التواصل)، وأضف قسمًا رابعًا لبطاقة.',
 ],
 'quiz': [
   {'q': 'لماذا نكتب meta viewport؟', 'options': ['ليعمل الموقع بلا إنترنت', 'ليعرض الجوال الصفحة بعرضه الحقيقي لا مصغّرة', 'لتسريع التحميل', 'لتغيير اتجاه الصفحة'], 'correct': 1, 'explain': 'بدونه يفترض الجوال عرضًا وهميًا (~980px) ويصغّر الصفحة، فتصبح القراءة مؤلمة.'},
   {'q': 'ما معنى mobile first؟', 'options': ['تصميم نسخة للجوال فقط', 'كتابة تنسيق الجوال أساسًا ثم توسيعه بـ min-width', 'منع الجوال من الدخول', 'استخدام تطبيق جوال'], 'correct': 1, 'explain': 'تبدأ بالشاشة الصغيرة كأساس، ثم تضيف تنسيقات أكبر بـ min-width — كود أقل وفوضى أقل.'},
   {'q': 'ما وظيفة clamp(1.75rem, 4vw, 3.25rem)؟', 'options': ['تثبيت الحجم على 4vw', 'حجم يتمدد مع الشاشة بين حد أدنى وأقصى', 'تغيير الخط', 'إخفاء النص على الجوال'], 'correct': 1, 'explain': 'clamp تحدد حدًا أدنى وحدًا أقصى وقيمة مرنة بينهما، فتُغني عن media queries متعددة.'},
 ],
},
]
