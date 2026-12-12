# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'الشروط والعمليات المنطقية',
 'summary': 'كيف يتخذ البرنامج قرارًا: المقارنات، === بدل ==، الشروط المتشعبة، والعامل الثلاثي الذي يجعل الكود أقصر.',
 'minutes': 15,
 'body': '''
<p>البرنامج بلا شروط خط مستقيم لا يقرر شيئًا. الشروط هي أول ما يجعل الكود «ذكيًا»: إذا كان كذا افعل كذا، وإلا افعل غيره.</p>

<h2>المقارنة: استخدم دائمًا ===</h2>
[[code:js
5 === 5      // true  (قيمة ونوع)
5 == "5"     // true  (يقارن بعد تحويل النوع — لا تستخدمه)
5 !== 6      // true
5 > 3        // true
"أ" < "ب"    // true  (ترتيب أبجدي)
]]
<p><code>==</code> يحوّل الأنواع تلقائيًا فينتج عنه سلوك غريب: <code>0 == ""</code> صحيحة، و<code>null == undefined</code> صحيحة. <code>===</code> يقارن القيمة والنوع معًا، وهو ما تريده في 100% من الحالات.</p>

<h2>if و else</h2>
[[code:js
const score = 82;

if (score >= 90) {
  console.log("ممتاز");
} else if (score >= 75) {
  console.log("جيد جدًا");
} else if (score >= 50) {
  console.log("ناجح");
} else {
  console.log("يحتاج مراجعة");
}
]]
<p>لاحظ ترتيب الفحص: من الأعلى للأدنى. لو بدأت بـ <code>score >= 50</code>، لأصبح كل أحد ناجحًا وتوقف الفحص عند أول شرط يتحقق.</p>

<h2>العوامل المنطقية</h2>
[[code:js
const age = 20;
const hasTicket = true;

if (age >= 18 && hasTicket) {
  console.log("يمكنه الدخول");
}

if (age < 18 || !hasTicket) {
  console.log("ممنوع الدخول");
}

// نفي
const isOpen = false;
console.log(!isOpen); // true
]]
<ul>
  <li><code>&amp;&amp;</code> (و): يتحقق الشرطان.</li>
  <li><code>||</code> (أو): يكفي شرط واحد.</li>
  <li><code>!</code> (ليس): يقلب القيمة.</li>
  <li>الترتيب: <code>!</code> أولًا، ثم <code>&amp;&amp;</code>، ثم <code>||</code>. عند الشك ضع أقواسًا.</li>
</ul>

<h2>القيم التي تُعتبر false</h2>
<p>في JavaScript كل قيمة تُعتبر صحيحة إلا ست قيم: <code>false</code>، <code>0</code>، <code>""</code>، <code>null</code>، <code>undefined</code>، <code>NaN</code>. هذا يعني أن <code>if (name)</code> يكفي للتحقق من أن النص غير فارغ.</p>
[[code:js
const name = "";

if (name) {
  console.log("مرحبًا " + name);
} else {
  console.log("لم تكتب اسمك");
}
]]

<h2>العامل الثلاثي</h2>
[[code:js
const isMember = true;
const price = isMember ? 80 : 120;
const label = `السعر: ${price} جنيهًا`;
]]
<p>سطر واحد بدل خمسة. استخدمه للاختيار البسيط فقط؛ إذا احتجت شروطًا متداخلة، ارجع إلى <code>if</code> لأن القراءة أهم من الاختصار.</p>

<h2>switch للحالات المتعددة</h2>
[[code:js
const day = "الجمعة";

switch (day) {
  case "الجمعة":
  case "السبت":
    console.log("عطلة");
    break;
  default:
    console.log("يوم عمل");
}
]]
<p>لا تنسَ <code>break</code>، وإلا انتقل التنفيذ إلى الحالة التالية (وهو أحيانًا مفيد عن قصد، كما في المثال أعلاه).</p>
''',
 'exercises': [
   '<b>تصنيف العمر:</b> اكتب شرطًا يطبع «طفل» تحت 13، و«مراهق» حتى 19، و«بالغ» بعدها. اختبره بثلاث قيم.',
   '<b>تحقق من النموذج:</b> تحقق أن البريد يحتوي على <code>@</code> وأن كلمة المرور أطول من 8 أحرف، واطبع سبب الرفض المناسب.',
   '<b>الثلاثي:</b> حوّل شرط if/else بسيطًا في كودك إلى عامل ثلاثي، ثم احكم أي النسختين أسهل للقراءة.',
 ],
 'quiz': [
   {'q': 'لماذا نفضّل === على ==؟', 'options': ['لأنه أسرع', 'لأنه يقارن النوع والقيمة بلا تحويل خفي', 'لأن == لا يعمل مع النصوص', 'لا فرق بينهما'], 'correct': 1, 'explain': '== يحوّل الأنواع تلقائيًا فينتج سلوك غريب مثل 0 == ""، بينما === دقيق.'},
   {'q': 'أي قيمة تُعتبر صحيحة (truthy) في الشرط؟', 'options': ['0', '"" (نص فارغ)', '"0"', 'null'], 'correct': 2, 'explain': 'أي نص غير فارغ صحيح، حتى لو كان "0". أما 0 الرقمي والنص الفارغ فكلاهما false.'},
   {'q': 'ما ناتج isMember ? 80 : 120 عندما تكون isMember مساوية false؟', 'options': ['80', '120', 'undefined', 'خطأ'], 'correct': 1, 'explain': 'العامل الثلاثي يختار القيمة بعد النقطتين عندما يكون الشرط غير محقق.'},
 ],
},
{
 'title': 'المصفوفات والحلقات',
 'summary': 'تخزين قائمة قيم ومعالجتها: push وmap وfilter، والحلقات التي تمر عليها، والفرق بين for وforEach.',
 'minutes': 18,
 'body': '''
<p>المصفوفة قائمة مرتّبة من القيم. عندما تتعامل مع أكثر من عنصر واحد — دروس، منتجات، رسائل — تحتاج مصفوفة وحلقة.</p>

<h2>إنشاء المصفوفة والوصول إليها</h2>
[[code:js
const lessons = ["HTML", "CSS", "JavaScript", "Python"];

console.log(lessons[0]);        // "HTML" — العد يبدأ من صفر
console.log(lessons.length);    // 4
console.log(lessons[lessons.length - 1]); // "Python"

lessons.push("React");          // إضافة في النهاية
lessons.unshift("Git");         // إضافة في البداية
lessons.pop();                  // حذف الأخير
console.log(lessons.indexOf("CSS")); // 1
console.log(lessons.includes("CSS")); // true
]]
<p>العدّ من صفر ليس تعقيدًا مقصودًا: آخر عنصر دائمًا <code>length - 1</code>. عندما تنسى هذا، تحصل على <code>undefined</code> وتظن أن هناك خطأً غامضًا.</p>

<h2>الحلقة for</h2>
[[code:js
const lessons = ["HTML", "CSS", "JavaScript"];

for (let i = 0; i < lessons.length; i++) {
  console.log(i + 1, lessons[i]);
}

// أو الأوضح، بلا مؤشر:
for (const lesson of lessons) {
  console.log(lesson);
}
]]
<p>و<code>for...of</code> هو الخيار الافتراضي للقراءة. أما <code>for...in</code> فمخصص لمفاتيح الكائنات، لا للمصفوفات.</p>

<h2>while</h2>
[[code:js
let attempts = 0;

while (attempts < 3) {
  console.log("محاولة رقم " + (attempts + 1));
  attempts++;
}
]]
<div class="callout warn"><span class="ic">!</span><div><b>الحلقة اللانهائية</b><p>إذا نسيت <code>attempts++</code> سيتجمد التبويب. الحل: تأكد أن شيئًا داخل الحلقة يقرّبك من نهاية الشرط. وإن حدث، أغلق التبويب — لا تنتظر.</p></div></div>

<h2>الدوال التي تعمل على المصفوفات</h2>
<p>هذه أهم أربع دوال، وستستخدمها كل يوم:</p>
[[code:js
const prices = [120, 80, 250, 40];

// map: تحويل كل عنصر
const withTax = prices.map(p => p * 1.14);
console.log(withTax); // [136.8, 91.2, 285, 45.6]

// filter: اختيار عناصر تحقق شرطًا
const cheap = prices.filter(p => p < 100);
console.log(cheap); // [80, 40]

// find: أول عنصر يطابق
const first = prices.find(p => p > 100);
console.log(first); // 120

// reduce: تجميع في قيمة واحدة
const total = prices.reduce((sum, p) => sum + p, 0);
console.log(total); // 490
]]
<p><code>map</code> ترجع مصفوفة بنفس الطول، و<code>filter</code> ترجع مصفوفة أقصر أو فارغة، و<code>find</code> ترجع عنصرًا واحدًا أو <code>undefined</code>. الثلاثة لا تعدّل المصفوفة الأصلية.</p>

<h2>مصفوفة كائنات: الشكل الحقيقي للبيانات</h2>
[[code:js
const students = [
  { name: "سارة", score: 92 },
  { name: "عمر", score: 64 },
  { name: "ليلى", score: 88 },
];

const passed = students.filter(s => s.score >= 70);
const names = passed.map(s => s.name);
const average = students.reduce((sum, s) => sum + s.score, 0) / students.length;

console.log(names);    // ["سارة", "ليلى"]
console.log(average);  // 81.33...
]]
<p>هذا النمط — <code>filter</code> ثم <code>map</code> ثم <code>reduce</code> — هو قلب معالجة البيانات في JavaScript. أتقنه هنا، وسيخدمك في كل مشروع.</p>
''',
 'exercises': [
   '<b>قائمة مهام:</b> أنشئ مصفوفة بأربع مهام نصية، واطبعها مرقّمة باستخدام <code>for...of</code> مع عدّاد.',
   '<b>فلترة:</b> من مصفوفة أسعار، اطبع الأسعار الأقل من 100، ثم مجموعها بـ <code>reduce</code>.',
   '<b>أسماء فقط:</b> من مصفوفة كائنات (اسم + مدينة)، اطبع أسماء من يسكن القاهرة فقط.',
 ],
 'quiz': [
   {'q': 'ما قيمة lessons[1] في ["HTML", "CSS", "JS"]؟', 'options': ['"HTML"', '"CSS"', '"JS"', 'undefined'], 'correct': 1, 'explain': 'العد يبدأ من صفر: العنصر الأول في الفهرس 0، والثاني في 1.'},
   {'q': 'أي دالة ترجع مصفوفة جديدة بتحويل كل عنصر؟', 'options': ['filter', 'find', 'map', 'push'], 'correct': 2, 'explain': 'map تطبّق دالة على كل عنصر وترجع مصفوفة بنفس الطول.'},
   {'q': 'ما وظيفة reduce؟', 'options': ['تحذف عناصر', 'تجمّع المصفوفة في قيمة واحدة', 'ترتّب المصفوفة', 'تبحث عن عنصر'], 'correct': 1, 'explain': 'reduce تمرّ على العناصر مع قيمة مجمّعة (sum) وتنتهي بقيمة واحدة مثل المجموع.'},
 ],
},
]
