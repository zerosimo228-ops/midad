# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'الدوال والنطاق',
 'summary': 'تجميع الكود في قطع صغيرة قابلة لإعادة الاستخدام: المعاملات، return، الدوال السهمية، والنطاق الذي يفسّر معظم الأخطاء الغامضة.',
 'minutes': 18,
 'body': '''
<p>الدالة قطعة كود لها اسم، تأخذ مدخلات، وترجع نتيجة. بدون دوال يصبح برنامجك صفحة واحدة طويلة لا يمكن اختبارها ولا إصلاحها. الدوال هي الفرق بين سكربت وبرنامج.</p>

<h2>التعريف والاستدعاء</h2>
[[code:js
function greet(name) {
  return "مرحبًا " + name;
}

const msg = greet("إسلام");
console.log(msg); // "مرحبًا إسلام"
]]
<ul>
  <li><code>name</code> هنا <strong>معامل</strong> (parameter): مكان للقيمة.</li>
  <li><code>"إسلام"</code> عند الاستدعاء هو <strong>الوسيط</strong> (argument): القيمة الفعلية.</li>
  <li><code>return</code> تُخرج النتيجة وتنهي الدالة فورًا. أي سطر بعدها لا يُنفَّذ.</li>
</ul>

<h2>بلا return: undefined</h2>
[[code:js
function addBad(a, b) {
  a + b;          // النتيجة تُحسب وتُرمى
}

function add(a, b) {
  return a + b;
}

console.log(addBad(2, 3)); // undefined
console.log(add(2, 3));    // 5
]]
<p>هذا الخطأ يتكرر كثيرًا: تكتب الحساب وتنسى <code>return</code>، فتحصل على <code>undefined</code> وتظن أن الحساب خطأ.</p>

<h2>الدوال السهمية</h2>
[[code:js
const add = (a, b) => a + b;
const square = n => n * n;
const greet = name => `مرحبًا ${name}`;

// مع جسم كامل
const priceAfterTax = (price, rate = 0.14) => {
  const tax = price * rate;
  return price + tax;
};

console.log(priceAfterTax(100));      // 114
console.log(priceAfterTax(100, 0.1)); // 110
]]
<p>القيمة الافتراضية (<code>rate = 0.14</code>) تُستخدم عندما لا تُمرَّر قيمة. وهي أفضل من كتابة <code>if (!rate) rate = 0.14</code> داخل الدالة.</p>

<h2>النطاق (scope)</h2>
[[code:js
const appName = "مِداد"; // نطاق عام

function showTitle() {
  const suffix = " — تعلّم"; // نطاق الدالة
  console.log(appName + suffix);
}

showTitle();
console.log(suffix); // ReferenceError
]]
<p>قاعدة واحدة: المتغيّر يعيش داخل الكتلة التي أُعلن فيها. الدالة ترى ما حولها، لكن الخارج لا يرى ما داخلها. هذا يحمي بياناتك من التعديل العشوائي.</p>
<div class="callout tip"><span class="ic">i</span><div><b>لماذا let داخل الحلقة؟</b><p><code>let</code> في <code>for</code> تصنع متغيّرًا جديدًا لكل دورة، ولهذا يعمل <code>i</code> كما تتوقع. <code>var</code> لا تفعل ذلك، ومن هنا جاءت مئات الأخطاء القديمة.</p></div></div>

<h2>دوال تستدعي دوالًا</h2>
[[code:js
const toNumber = value => Number(value);
const isEven = n => n % 2 === 0;

function describe(value) {
  const n = toNumber(value);
  if (Number.isNaN(n)) return "قيمة غير رقمية";
  return isEven(n) ? `${n} عدد زوجي` : `${n} عدد فردي`;
}

console.log(describe("42"));  // "42 عدد زوجي"
console.log(describe("abc")); // "قيمة غير رقمية"
]]
<p>لاحظ <code>return</code> المبكر: يخرج من الدالة عند الحالة الاستثنائية، فتبقى بقية الكود مستقيمة بلا تعشيش. هذه عادة تُنظّف كل دالة تكتبها.</p>

<h2>دالة جيدة: صغيرة وواضحة</h2>
<ul>
  <li>تفعل شيئًا واحدًا، واسمها يقول ما تفعله.</li>
  <li>تأخذ ما تحتاجه كمعاملات، لا تقرأ متغيّرات عامة.</li>
  <li>ترجع قيمة بدل أن تطبع فقط — الدالة التي ترجع يمكن اختبارها وإعادة استخدامها.</li>
</ul>
''',
 'exercises': [
   '<b>دالة حساب:</b> اكتب <code>calcTotal(price, qty, taxRate = 0.14)</code> ترجع الإجمالي بعد الضريبة، واطبع الناتج بمنزلتين عشريتين.',
   '<b>دالة تحقق:</b> اكتب دالة ترجع <code>true</code> إذا كان البريد يحتوي على @ ونقطة بعدها، و<code>false</code> غير ذلك.',
   '<b>اختبر النطاق:</b> أعلن متغيّرًا داخل دالة واطبعه خارجها. اقرأ الخطأ، ثم اشرح لنفسك سببه في سطر واحد.',
 ],
 'quiz': [
   {'q': 'ماذا ترجع دالة لا تحتوي return؟', 'options': ['0', 'null', 'undefined', 'خطأ'], 'correct': 2, 'explain': 'بدون return ترجع الدالة undefined، وهو سبب شائع لنتائج «فارغة» في الكود.'},
   {'q': 'ما فائدة القيمة الافتراضية للمعامل؟', 'options': ['تسرّع الدالة', 'تُستخدم عندما لا تُمرَّر قيمة للمعامل', 'تمنع الأخطاء كلها', 'تجعل المعامل اختياريًا فقط في TypeScript'], 'correct': 1, 'explain': 'priceAfterTax(100) يستخدم 0.14 تلقائيًا، فلا حاجة لفحص داخلي.'},
   {'q': 'أين يعيش المتغيّر المُعلَن داخل دالة؟', 'options': ['في كل الصفحة', 'داخل الدالة فقط', 'في window', 'في الذاكرة الدائمة'], 'correct': 1, 'explain': 'نطاق الدالة: تراه الدالة وأبناؤها، ولا يراه ما خارجها.'},
 ],
},
{
 'title': 'الكائنات و JSON',
 'summary': 'تمثيل شيء حقيقي بخصائصه: كائنات، دوال داخلها، تفكيك، ثم JSON لغة تبادل البيانات مع أي خادم.',
 'minutes': 20,
 'body': '''
<p>المصفوفة تجيب على سؤال «كم عدد؟»، والكائن يجيب على «ما هي صفات هذا الشيء؟». كل بيانات حقيقية تقريبًا — مستخدم، منتج، طلب — كائن.</p>

<h2>الكائن: مفتاح وقيمة</h2>
[[code:js
const student = {
  name: "سارة",
  age: 21,
  track: "JavaScript",
  isActive: true,
};

console.log(student.name);        // "سارة"
console.log(student["track"]);    // "JavaScript"

student.city = "الزقازيق";         // إضافة خاصية
student.age = 22;                  // تعديل
delete student.isActive;           // حذف
]]
<p>النقطة للوصول المباشر، والأقواس المربعة عندما يكون المفتاح متغيّرًا: <code>student[key]</code>. وهذا الفرق مهم في الحلقات.</p>

<h2>كائنات متداخلة ودوال</h2>
[[code:js
const course = {
  title: "JavaScript",
  lessons: 8,
  author: { name: "إسلام", role: "مدرّب" },
  progress() {
    return `${this.lessons} دروس`;
  },
};

console.log(course.author.name); // "إسلام"
console.log(course.progress());  // "8 دروس"
]]
<p><code>this</code> داخل الدالة يشير إلى الكائن نفسه. لا تستخدمه مع الدوال السهمية: السهمية لا تصنع <code>this</code> خاصًا بها.</p>

<h2>التفكيك: كود أنظف</h2>
[[code:js
const student = { name: "سارة", age: 21, track: "JS" };

const { name, track } = student;
console.log(name, track); // "سارة" "JS"

function show({ name, age }) {
  return `${name} — ${age} سنة`;
}
console.log(show(student));
]]
<p>وبدل نسخ الكائن كاملًا، استخدم الانتشار لتعديل جزء:</p>
[[code:js
const updated = { ...student, age: 22 };
console.log(updated.age);    // 22
console.log(student.age);    // 21 — الأصل لم يتغير
]]

<h2>الحلقات على الكائنات</h2>
[[code:js
const scores = { html: 90, css: 85, js: 78 };

for (const key in scores) {
  console.log(key, scores[key]);
}

console.log(Object.keys(scores));   // ["html","css","js"]
console.log(Object.values(scores)); // [90,85,78]
console.log(Object.entries(scores)); // [["html",90], ...]
]]

<h2>JSON: ما يعبر الشبكة</h2>
<p>JSON صيغة نصية لتمثيل البيانات، وهي اللغة المشتركة بين المتصفح والخادم. شكلها يشبه كائن JavaScript لكن بمفاتيح بين علامات تنصيص، وبلا دوال.</p>
[[code:js
const user = { id: 7, name: "عمر", tags: ["js", "css"] };

const text = JSON.stringify(user);
console.log(text); // {"id":7,"name":"عمر","tags":["js","css"]}

const back = JSON.parse(text);
console.log(back.name); // "عمر"

// تخزين في المتصفح
localStorage.setItem("user", text);
const saved = JSON.parse(localStorage.getItem("user") || "{}");
]]
<div class="callout warn"><span class="ic">!</span><div><b>localStorage يحفظ نصوصًا فقط</b><p>لو خزّنت كائنًا مباشرة ستحصل على <code>"[object Object]"</code>. حوّله بـ <code>JSON.stringify</code> دائمًا، واقرأه بـ <code>JSON.parse</code>. واستخدم <code>|| "{}"</code> لأن القيمة قد تكون null في أول زيارة.</p></div></div>
''',
 'exercises': [
   '<b>بطاقة كتاب:</b> أنشئ كائنًا لكتاب (عنوان، مؤلف، صفحات، مقروء) واطبع جملة منه بعلامات القالب.',
   '<b>تحديث بلا تعديل:</b> أنشئ نسخة معدّلة من كائنك بخاصية صفحات جديدة باستخدام الانتشار، وتأكد أن الأصل لم يتغيّر.',
   '<b>JSON:</b> حوّل كائنًا إلى نص، اطبعه، ثم أعده كائنًا واقرأ خاصية منه. خزّنه في <code>localStorage</code> واسترجعه.',
 ],
 'quiz': [
   {'q': 'كيف تقرأ خاصية name من كائن user؟', 'options': ['user->name', 'user.name', 'user(name)', 'user::name'], 'correct': 1, 'explain': 'النقطة للوصول المباشر، أو user["name"] إن كان المفتاح متغيّرًا.'},
   {'q': 'ما الذي يفعله JSON.stringify؟', 'options': ['يحوّل النص إلى كائن', 'يحوّل الكائن إلى نص JSON', 'ينسخ الكائن', 'يحذف الدوال'], 'correct': 1, 'explain': 'stringify يحوّل كائنًا إلى نص للتخزين أو الإرسال، وparse يعكس العملية.'},
   {'q': 'ماذا يحدث لو خزّنت كائنًا في localStorage دون تحويل؟', 'options': ['يُحفظ كما هو', 'يُحفظ النص "[object Object]"', 'يحدث خطأ فوري', 'يُحذف تلقائيًا'], 'correct': 1, 'explain': 'localStorage يخزّن نصوصًا، فيحوّل الكائن إلى نص عام غير قابل للاسترجاع.'},
 ],
},
]
