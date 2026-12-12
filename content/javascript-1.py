# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'ما هي JavaScript وكيف تشغّلها',
 'summary': 'لغة المتصفح الوحيدة، وكيف تكتب أول سطر وتقرأ أول خطأ، وأين تجد رسائل الأخطاء بدل التخمين.',
 'minutes': 12,
 'body': '''
<p>HTML بنية، CSS شكل، وJavaScript <strong>سلوك</strong>. هي اللغة التي تجعل الصفحة تتفاعل: تحسب، تتحقق، تغيّر المحتوى، تحفظ، وتتصل بالخادم. وهي اليوم تعمل في المتصفح وعلى الخادم (Node.js) وعلى الجوال.</p>

<h2>أين تُشغَّل؟</h2>
<p>أسرع مكان للتجربة هو console في المتصفح: افتح أي صفحة، اضغط <code>F12</code>، ثم تبويب Console. اكتب <code>2 + 2</code> واضغط Enter. سترى <code>4</code>. هذه بيئة حقيقية كاملة، بلا تنصيب أي شيء.</p>
<p>وللكود الذي يخص صفحتك، اربط ملفًا في نهاية <code>body</code>:</p>
[[code:html
<body>
  <h1 id="title">مرحبًا</h1>

  <!-- الكود في نهاية body ليجد العناصر جاهزة -->
  <script src="app.js"></script>
</body>
]]
<p>لماذا في النهاية؟ لأن المتصفح يقرأ الصفحة من أعلى لأسفل. لو وضعت السكربت في <code>head</code> وحاول الوصول إلى عنصر لم يُقرأ بعد، ستحصل على <code>null</code>.</p>

<h2>أول سطر مفيد</h2>
[[code:js app.js
const title = document.getElementById("title");
title.textContent = "مرحبًا يا إسلام";

console.log("الصفحة جاهزة");
]]
<p>سطران: الأول يجد العنصر ويحفظه، والثاني يغيّر نصه. الدالة <code>console.log</code> تطبع في الكونسول، وهي أداة التشخيص الأولى في كل مشروع.</p>

<h2>قراءة الأخطاء: المهارة الحقيقية</h2>
<p>عندما لا يعمل الكود، لا تخمّن. افتح Console واقرأ الرسالة. أشهر ثلاثة أخطاء ستراها:</p>
<ul>
  <li><code>ReferenceError: x is not defined</code> — تستخدم اسمًا غير موجود. غالبًا خطأ إملائي أو متغيّر خارج النطاق.</li>
  <li><code>TypeError: Cannot read properties of null</code> — العنصر غير موجود، أو الكود يعمل قبل وجوده.</li>
  <li><code>SyntaxError: Unexpected token</code> — قوس أو فاصلة ناقصة. الرقم بجانب الرسالة هو رقم السطر.</li>
</ul>
<div class="callout"><span class="ic">!</span><div><b>لا تخف من اللون الأحمر</b><p>الخطأ معلومة، لا عقاب. كل مطوّر يرى مئات الأخطاء يوميًا. الفرق أنه يقرأ أول سطر من الرسالة بدل أن يغيّر الكود عشوائيًا.</p></div></div>

<h2>console أكثر من log</h2>
[[code:js
console.log("رسالة عادية");
console.warn("تحذير: قيمة غير متوقعة");
console.error("خطأ حقيقي");

const user = { name: "سارة", age: 21 };
console.table(user);
console.log({ user });
]]
<p>و<code>console.table</code> يعرض المصفوفات والكائنات كجدول، وهو أفضل من طباعة عشرين سطرًا.</p>

<h2>أشهر أخطاء البداية</h2>
<ul>
  <li>حساسية حالة الأحرف: <code>myName</code> ليست <code>myname</code>.</li>
  <li>نقطتان بدل فاصلة منقوطة: <code>if (x &gt; 2);</code> تُنهي الشرط فورًا وتبقى الكتلة منفصلة.</li>
  <li>علامة يساوي واحدة في المقارنة: <code>if (x = 5)</code> تُسنِد وتكون صحيحة دائمًا.</li>
</ul>
''',
 'exercises': [
   '<b>أول أمر:</b> افتح الكونسول ونفّذ <code>console.log("اسمك")</code>، ثم <code>document.title</code> وشاهد عنوان الصفحة الحالية.',
   '<b>غيّر الصفحة:</b> أنشئ صفحة فيها <code>h1</code> بـ id، وملف <code>app.js</code> يغيّر نصه ولونه عبر <code>style</code>.',
   '<b>اصنع خطأ:</b> اكتب اسم متغيّر غير معرّف عن قصد، واقرأ اسم الخطأ ورقم السطر. ثم أصلحه.',
 ],
 'quiz': [
   {'q': 'ما وظيفة JavaScript في الصفحة؟', 'options': ['بنية المحتوى', 'الشكل والألوان', 'السلوك والتفاعل', 'استضافة الملفات'], 'correct': 2, 'explain': 'HTML بنية، CSS شكل، JS سلوك: الحساب والتفاعل وتغيير الصفحة.'},
   {'q': 'أين يُفضّل وضع وسم script الذي يحتاج عناصر الصفحة؟', 'options': ['في head قبل كل شيء', 'في نهاية body', 'داخل title', 'قبل DOCTYPE'], 'correct': 1, 'explain': 'في نهاية body تكون العناصر قد قرأت، فيجدها السكربت ولا يعيد null.'},
   {'q': 'ما معنى الخطأ TypeError: Cannot read properties of null؟', 'options': ['خطأ في الشبكة', 'العنصر الذي تحاول الوصول إليه غير موجود', 'نقص في الأقواس', 'المتصفح قديم'], 'correct': 1, 'explain': 'غالبًا querySelector لم يجد العنصر: إما اسم خاطئ أو الكود يعمل قبل وجود العنصر.'},
 ],
},
{
 'title': 'المتغيرات والأنواع',
 'summary': 'let و const، والنصوص والأرقام والقيم المنطقية، والفرق بين null وundefined، وكيف تحوّل بين الأنواع بثقة.',
 'minutes': 16,
 'body': '''
<p>المتغيّر اسم يشير إلى قيمة. تعلن متغيّرًا، تعطيه قيمة، ثم تستخدمه. في JavaScript الحديث لديك كلمتان فقط تحتاجهما.</p>

<h2>let و const</h2>
[[code:js
const name = "إسلام";   // لا يمكن إعادة إسنادها
let score = 0;          // يمكن تغييرها
score = score + 10;     // 10

// const يمنع إعادة الإسناد، لا تعديل المحتوى:
const tags = ["html", "css"];
tags.push("js");        // مسموح
// tags = [];           // خطأ
]]
<p>القاعدة العملية: <strong>const افتراضيًا</strong>، و<code>let</code> فقط عندما تعرف أن القيمة ستتغير. و<code>var</code> من عصر قديم، له سلوك نطاق غريب؛ لا تستخدمه في كود جديد.</p>

<h2>الأنواع الأساسية</h2>
[[code:js
const title = "درس JavaScript";  // string
const lessons = 8;                // number
const isFree = true;              // boolean
const nothing = null;             // null: قيمة فارغة متعمّدة
let notSet;                       // undefined: لم تُعطَ قيمة

console.log(typeof title);   // "string"
console.log(typeof lessons); // "number"
console.log(typeof isFree);  // "boolean"
]]
<p>الفرق بين <code>null</code> و<code>undefined</code> ليس فلسفة: <code>undefined</code> يعني «لم تُحدَّد بعد»، و<code>null</code> يعني «هنا لا شيء، بقرار مني». استخدم كل واحدة بمعناها، وسيصبح كودك أوضح.</p>
<p>وهناك <code>Symbol</code> و<code>BigInt</code> و<code>object</code> — ستقابلها لاحقًا. أهم نوع مركّب هو <code>object</code>، وسنأتي إليه في درس الكائنات.</p>

<h2>النصوص: قوالب أفضل من الجمع</h2>
[[code:js
const name = "سارة";
const score = 92;

// قديم ومزعج
console.log("الطالبة " + name + " حصلت على " + score);

// حديث وواضح
console.log(`الطالبة ${name} حصلت على ${score}`);
]]
<p>علامات القالب (backticks) تسمح بإدخال متغيّرات داخل النص وبكتابة عدة أسطر. استخدمها دائمًا.</p>
[[code:js
const msg = `مرحبًا ${name}،
نتيجتك ${score >= 90 ? "ممتازة" : "جيدة"}.`;
]]
<p>النص في JavaScript سلسلة أحرف: <code>title.length</code> طوله، و<code>title.toUpperCase()</code> يكبّره، و<code>title.includes("JS")</code> يبحث داخله، و<code>title.slice(0, 4)</code> يقتطع جزءًا. والسلاسل <strong>غير قابلة للتغيير</strong>: كل دالة ترجع نصًا جديدًا.</p>

<h2>التحويل بين الأنواع</h2>
[[code:js
Number("42")      // 42
Number("42px")    // NaN — ليس رقمًا
parseInt("42px")  // 42 — يقرأ حتى أول حرف غير رقمي
String(42)        // "42"
Boolean(0)        // false
Boolean("0")      // true — أي نص غير فارغ صحيح!
]]
<div class="callout warn"><span class="ic">!</span><div><b>فخّان يقع فيهما الجميع</b><p>الأول: <code>"5" + 1</code> يساوي <code>"51"</code>، لأن <code>+</code> مع نص يعني دمجًا. الثاني: <code>"5" - 1</code> يساوي <code>4</code>، لأن الطرح يحوّل للنص إلى رقم. استخدم <code>Number()</code> صراحة بدل الاعتماد على هذا.</p></div></div>

<h2>الأرقام</h2>
[[code:js
const price = 19.99;
const qty = 3;

console.log(price * qty);          // 59.97000000000001
console.log((price * qty).toFixed(2)); // "59.97"
console.log(Math.round(4.6));      // 5
console.log(Number.isInteger(4));  // true
]]
<p>الكسور العشرية في أي لغة برمجة تقريبية. للحسابات المالية استخدم <code>toFixed</code> للعرض، أو تعامل بالقروش (أعداد صحيحة) لتتجنّب الأخطاء.</p>
''',
 'exercises': [
   '<b>بطاقة تعريف:</b> أعلن <code>const</code> لاسمك وعمرك ومدينتك، واطبع جملة واحدة بعلامات القالب.',
   '<b>احسب:</b> احسب سعر ثلاث قطع بسعر 19.99، واطبع الناتج بمنزلتين عشريتين فقط.',
   '<b>اختبر الأنواع:</b> اطبع <code>typeof</code> لخمس قيم مختلفة، ثم توقّع ناتج <code>"5" + 1</code> و<code>"5" - 1</code> قبل التنفيذ.',
 ],
 'quiz': [
   {'q': 'أي كلمة تستخدم لمتغيّر لن تتغير قيمته؟', 'options': ['let', 'const', 'var', 'static'], 'correct': 1, 'explain': 'const تمنع إعادة الإسناد. لكنها لا تمنع تعديل محتوى المصفوفة أو الكائن.'},
   {'q': 'ما ناتج "5" + 1؟', 'options': ['6', '"51"', 'NaN', 'خطأ'], 'correct': 1, 'explain': 'مع وجود نص، عامل + يدمج. النتيجة نص "51" وليست جمعًا.'},
   {'q': 'ما الفرق بين null وundefined؟', 'options': ['لا فرق', 'undefined لم تُحدَّد قيمته، وnull قيمة فارغة متعمّدة', 'null للأرقام فقط', 'undefined خطأ في الكود'], 'correct': 1, 'explain': 'undefined يعني «لم يأتِ شيء بعد»، وnull يعني «هنا لا شيء بقرار صريح منك».'},
 ],
},
]
