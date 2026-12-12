# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'التعامل مع DOM',
 'summary': 'اختيار العناصر وتغييرها وإنشاء عناصر جديدة: كيف تصل JavaScript إلى الصفحة التي كتبتها بـ HTML.',
 'minutes': 20,
 'body': '''
<p>DOM هو الشجرة التي يبنيها المتصفح من HTML. JavaScript تتعامل معها ككائنات: تجد عنصرًا، تقرأ نصه، تغيّره، تضيف عنصرًا، تحذف آخر. هذا هو معنى «صفحة تفاعلية».</p>

<h2>الاختيار</h2>
[[code:js
// عنصر واحد
const title = document.querySelector("h1");
const card = document.querySelector(".card");
const box = document.getElementById("app"); // أسرع وأوضح للمعرّفات

// كل العناصر المطابقة (قائمة)
const links = document.querySelectorAll(".nav a");
console.log(links.length);

links.forEach(link => console.log(link.textContent));
]]
<p>استخدم <code>querySelector</code> بمحدد CSS تكتبه كما في ملف التنسيق: <code>.card</code>، <code>#app</code>، <code>ul li:first-child</code>. إن لم يجد شيئًا يرجع <code>null</code>، ولهذا تظهر أخطاء «Cannot read properties of null».</p>

<h2>القراءة والتغيير</h2>
[[code:js
const title = document.querySelector("#title");

title.textContent = "عنوان جديد";      // نص فقط — آمن
title.style.color = "#1f4fd8";         // نمط مباشر
title.classList.add("is-highlighted"); // أفضل من النمط المباشر
title.classList.toggle("is-hidden");
title.setAttribute("data-state", "done");

console.log(title.dataset.state); // "done"
]]
<div class="callout warn"><span class="ic">!</span><div><b>textContent لا innerHTML</b><p><code>innerHTML</code> يفسّر أي HTML داخل النص. إذا جاء النص من مستخدم، فهذه ثغرة XSS: يمكنه إدخال <code>&lt;script&gt;</code> أو صورة تتنصت. استخدم <code>textContent</code> للنصوص دائمًا، و<code>innerHTML</code> فقط لقطع HTML تكتبها بنفسك.</p></div></div>

<h2>إنشاء عناصر وإضافتها</h2>
[[code:js
const list = document.querySelector("#lessons");

const item = document.createElement("li");
item.textContent = "الدرس الخامس: الدوال";
item.className = "lesson";

list.appendChild(item);
// أو إدراج في موضع محدد: list.prepend(item)
// والحذف: item.remove()
]]

<h2>بناء قائمة من مصفوفة</h2>
<p>هذا النمط هو قلب كل تطبيق واجهات: بيانات ← عناصر. أضف إلى الصفحة:</p>
[[code:html
<ul id="lessons"></ul>
]]
[[code:js
const lessons = [
  { title: "المتغيرات", done: true },
  { title: "الشروط", done: true },
  { title: "الدوال", done: false },
];

const list = document.querySelector("#lessons");

list.innerHTML = lessons.map(lesson => `
  <li class="${lesson.done ? "done" : ""}">
    <span>${lesson.title}</span>
    <small>${lesson.done ? "مكتمل" : "لم يبدأ"}</small>
  </li>
`).join("");
]]
<p>هنا <code>innerHTML</code> مقبول لأن البيانات من عندك، لا من مستخدم. لاحظ <code>join("")</code>: بدونه تتحول المصفوفة إلى نص فيه فواصل.</p>

<h2>قراءة القيم من النموذج</h2>
[[code:html
<form id="addForm">
  <input id="taskInput" type="text" placeholder="مهمة جديدة">
  <button type="submit">إضافة</button>
</form>
<ul id="tasks"></ul>
]]
[[code:js
const input = document.querySelector("#taskInput");

console.log(input.value);        // النص المكتوب
input.value = "";                // تفريغ الحقل
console.log(input.checked);      // للـ checkbox
]]
<p>الحقل يعطي دائمًا <strong>نصًا</strong>، حتى لو كان <code>type="number"</code>. حوّله بـ <code>Number()</code> قبل أي حساب.</p>
''',
 'exercises': [
   '<b>غيّر عنوانًا:</b> أنشئ صفحة بعنوان وزر، وعند الضغط على الزر (سنغطي الأحداث في الدرس القادم — جرّب <code>onclick</code> مؤقتًا) غيّر نص العنوان.',
   '<b>قائمة من مصفوفة:</b> اعرض مصفوفة أسماء في <code>ul</code> باستخدام <code>map</code> و<code>innerHTML</code>.',
   '<b>أضف عنصرًا:</b> أضف عنصرًا جديدًا إلى القائمة بـ <code>createElement</code> و<code>appendChild</code>، ثم احذفه بـ <code>remove()</code>.',
 ],
 'quiz': [
   {'q': 'ما الذي يرجع querySelector عندما لا يجد العنصر؟', 'options': ['مصفوفة فارغة', 'undefined', 'null', 'خطأ فوري'], 'correct': 2, 'explain': 'يرجع null، ومن هنا رسالة Cannot read properties of null الشائعة.'},
   {'q': 'لماذا نفضّل textContent على innerHTML لنص من المستخدم؟', 'options': ['لأنه أسرع فقط', 'لأنه يمنع تنفيذ HTML وJavaScript من النص', 'لأن innerHTML لا يعمل في الجوال', 'لا فرق'], 'correct': 1, 'explain': 'innerHTML يفسّر النص كـ HTML، فيفتح باب XSS. textContent يعرضه نصًا آمنًا.'},
   {'q': 'ماذا ترجع input.value دائمًا؟', 'options': ['رقمًا', 'نصًا', 'قيمة منطقية', 'حسب type'], 'correct': 1, 'explain': 'قيمة الحقل نصية دائمًا، حتى مع type="number"، فحوّلها بـ Number().'},
 ],
},
{
 'title': 'الأحداث وتطبيق مهام كامل',
 'summary': 'الاستجابة للضغط والكتابة والإرسال، ثم نبني تطبيق مهام يعمل ويحفظ بياناته بعد إغلاق المتصفح.',
 'minutes': 26,
 'body': '''
<p>الحدث هو ما يفعله المستخدم: ضغط، كتابة، إرسال، تمرير. JavaScript تسمع الحدث وتنفّذ دالة. هذه هي الحلقة الأخيرة في الصورة: بيانات + DOM + أحداث = تطبيق.</p>

<h2>addEventListener</h2>
[[code:js
const button = document.querySelector("#save");

button.addEventListener("click", (event) => {
  console.log("تم الضغط");
  console.log(event.target); // العنصر الذي أُضغط عليه
});
]]
<p>أشهر الأحداث: <code>click</code>، <code>input</code>، <code>submit</code>، <code>keydown</code>، <code>change</code>، <code>DOMContentLoaded</code>.</p>

<h2>إرسال النموذج</h2>
[[code:js
const form = document.querySelector("#addForm");

form.addEventListener("submit", (event) => {
  event.preventDefault();       // امنع إعادة تحميل الصفحة
  const input = document.querySelector("#taskInput");
  const text = input.value.trim();

  if (!text) {
    input.focus();
    return;                     // خروج مبكر
  }

  addTask(text);
  input.value = "";
  input.focus();
});
]]
<p><code>preventDefault</code> هو السطر الذي يجعل تطبيقات الويب ممكنة: بدون إرسال النموذج يعيد تحميل الصفحة وتمسح كل شيء.</p>

<h2>تفويض الأحداث</h2>
<p>عندما تكون العناصر مضافة ديناميكيًا، اربط الحدث بالأب لا بكل طفل:</p>
[[code:js
const list = document.querySelector("#tasks");

list.addEventListener("click", (event) => {
  const btn = event.target.closest("[data-delete]");
  if (!btn) return;
  btn.closest("li").remove();
});
]]
<p><code>closest</code> تصعد من العنصر المضغوط إلى أقرب أب يطابق المحدد. هذا النمط يعمل مع أي عدد من العناصر، حتى التي تُضاف بعد ربط الحدث.</p>

<h2>تطبيق المهام كاملًا</h2>
[[code:html index.html
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>مهامي</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #f6f5f1; padding: 24px; }
    .app { max-width: 460px; margin: 0 auto; background: #fff; border-radius: 16px; padding: 22px; }
    form { display: flex; gap: 8px; margin-bottom: 16px; }
    input { flex: 1; padding: 10px 12px; border: 1px solid #ddd; border-radius: 9px; font: inherit; }
    button { padding: 10px 16px; border: 0; border-radius: 9px; background: #1f4fd8; color: #fff; font: inherit; cursor: pointer; }
    ul { list-style: none; padding: 0; margin: 0; }
    li { display: flex; align-items: center; gap: 10px; padding: 10px 0; border-bottom: 1px solid #eee; }
    li.done span { text-decoration: line-through; color: #999; }
    li span { flex: 1; cursor: pointer; }
    .del { background: none; color: #b42318; padding: 4px 8px; }
  </style>
</head>
<body>
  <div class="app">
    <h1>مهامي</h1>
    <form id="addForm">
      <input id="taskInput" type="text" placeholder="مهمة جديدة" autocomplete="off">
      <button type="submit">إضافة</button>
    </form>
    <ul id="tasks"></ul>
  </div>
  <script src="app.js"></script>
</body>
</html>
]]
[[code:js app.js
const STORE = "tasks.v1";

const form = document.querySelector("#addForm");
const input = document.querySelector("#taskInput");
const list = document.querySelector("#tasks");

let tasks = load();

function load() {
  try {
    return JSON.parse(localStorage.getItem(STORE)) || [];
  } catch (e) {
    return [];
  }
}

function save() {
  localStorage.setItem(STORE, JSON.stringify(tasks));
}

function render() {
  if (tasks.length === 0) {
    list.innerHTML = '<li><span style="color:#888">لا توجد مهام بعد. أضف أول مهمة.</span></li>';
    return;
  }
  list.innerHTML = tasks.map((task, i) => `
    <li class="${task.done ? "done" : ""}">
      <span data-toggle="${i}">${task.text}</span>
      <button class="del" data-delete="${i}" aria-label="حذف">حذف</button>
    </li>
  `).join("");
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  tasks.push({ text, done: false });
  input.value = "";
  save();
  render();
});

list.addEventListener("click", (e) => {
  const toggle = e.target.closest("[data-toggle]");
  const del = e.target.closest("[data-delete]");

  if (toggle) {
    const i = Number(toggle.dataset.toggle);
    tasks[i].done = !tasks[i].done;
    save();
    render();
  }

  if (del) {
    const i = Number(del.dataset.delete);
    tasks.splice(i, 1);
    save();
    render();
  }
});

render();
]]
<div class="callout tip"><span class="ic">i</span><div><b>جرّبه الآن</b><p>احفظ الملفين في مجلد واحد، وافتح <code>index.html</code>. أضف مهامًا، ثم أغلق المتصفح وافتحه: ستجدها كما هي. هذا أول تطبيق كامل لك — بيانات، واجهة، أحداث، وحفظ.</p></div></div>

<h2>ما بعده</h2>
<p>أصبحت تعرف كيف تبني تطبيقًا كاملًا بلا مكتبات. الخطوة التالية: <code>fetch</code> لجلب بيانات من خادم، ثم مكتبة مثل React لتنظيم الواجهات الكبيرة. لكن الأساس الذي بنيته الآن هو ما يجعل تعلمها سهلًا.</p>
''',
 'exercises': [
   '<b>أضف عدّادًا:</b> أضف إلى تطبيق المهام سطرًا يعرض «X مهام، منها Y مكتملة»، يتحدث تلقائيًا مع كل تغيير.',
   '<b>فلترة:</b> أضف ثلاثة أزرار: الكل، غير المكتملة، المكتملة. عند الضغط أعد رسم القائمة مصفّاة.',
   '<b>Enter للحفظ:</b> جرّب ربط <code>keydown</code> بحقل الإضافة، وتحقق من <code>event.key === "Enter"</code>. لاحظ أن النموذج يعالج Enter تلقائيًا.',
 ],
 'quiz': [
   {'q': 'ما وظيفة event.preventDefault في حدث submit؟', 'options': ['حذف النموذج', 'منع إعادة تحميل الصفحة الافتراضية', 'إرسال البيانات للخادم', 'تفريغ الحقول'], 'correct': 1, 'explain': 'بدونه يعيد المتصفح تحميل الصفحة وتمسح الحالة كلها.'},
   {'q': 'لماذا نربط حدث الحذف بالأب ul لا بكل زر؟', 'options': ['لأن الأزرار لا تقبل الأحداث', 'لأن العناصر المضافة لاحقًا لن يكون لها مستمع', 'لأنه أبطأ', 'لأن event.target لا يعمل مع الأزرار'], 'correct': 1, 'explain': 'تفويض الأحداث: مستمع واحد على الأب يغطي العناصر الحالية والمستقبلية.'},
   {'q': 'كيف نحفظ مصفوفة كائنات في localStorage؟', 'options': ['localStorage.setItem("k", tasks)', 'localStorage.setItem("k", JSON.stringify(tasks))', 'localStorage.push(tasks)', 'tasks.save()'], 'correct': 1, 'explain': 'localStorage يخزّن نصوصًا، فتحوّل المصفوفة بـ JSON.stringify وتقرأها بـ JSON.parse.'},
 ],
},
]
