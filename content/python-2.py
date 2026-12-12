# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'الشروط والحلقات',
 'summary': 'if وelif وelse، ثم for وwhile وrange، وكيف تكتب حلقات مقروءة بلا أخطاء إزاحة.',
 'minutes': 16,
 'body': '''
<p>الشروط تجعل البرنامج يقرر، والحلقات تجعله يكرر. هاتان الأداتان تكفيان لكتابة سكربتات مفيدة فعلًا.</p>

<h2>if وelif وelse</h2>
[[code:py
score = 82

if score >= 90:
    print("ممتاز")
elif score >= 75:
    print("جيد جدًا")
elif score >= 50:
    print("ناجح")
else:
    print("يحتاج مراجعة")
]]
<p>الفحص من الأعلى للأسفل، ويتوقف عند أول شرط يتحقق. لاحظ النقطتين <code>:</code> في نهاية كل شرط، والإزاحة في السطر التالي.</p>

<h2>الشروط المركّبة</h2>
[[code:py
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("يمكنه الدخول")

if age < 18 or not has_ticket:
    print("ممنوع")
]]
<p>في Python تُكتب <code>and</code> و<code>or</code> و<code>not</code> بكلمات واضحة، لا برموز. وهذا أحد أسباب قراءتها السهلة.</p>

<h2>القيم التي تُعتبر False</h2>
<p><code>False</code>، <code>0</code>، <code>""</code>، <code>[]</code>، <code>{}</code>، <code>None</code>. ولهذا يكفي هذا الفحص:</p>
[[code:py
name = input("اسمك؟ ").strip()

if name:
    print(f"مرحبًا {name}")
else:
    print("لم تكتب اسمًا")
]]

<h2>حلقة for</h2>
[[code:py
for i in range(3):
    print(i)          # 0 1 2

for letter in "بايثون":
    print(letter)

names = ["سارة", "عمر", "ليلى"]
for name in names:
    print(f"مرحبًا {name}")
]]
<p><code>range(3)</code> تعطي 0 و1 و2. و<code>range(1, 4)</code> من 1 إلى 3. و<code>range(0, 10, 2)</code> كل خطوتين.</p>

<h2>enumerate وzip</h2>
[[code:py
names = ["سارة", "عمر"]

for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")

prices = [100, 250]
quantities = [2, 1]

for price, qty in zip(prices, quantities):
    print(price * qty)
]]
<p>بدل إدارة عدّاد يدويًا، <code>enumerate</code> تعطيك الرقم والعنصر معًا. و<code>zip</code> تمشي على قائمتين بالتوازي.</p>

<h2>while</h2>
[[code:py
attempts = 0

while attempts < 3:
    code = input("أدخل الرمز: ")
    if code == "1234":
        print("صحيح")
        break
    attempts += 1
else:
    print("استنفدت المحاولات")
]]
<p><code>break</code> تخرج من الحلقة فورًا، و<code>continue</code> تتخطى الدورة الحالية وتكمل. و<code>else</code> بعد <code>while</code> تُنفَّذ فقط إذا انتهت الحلقة بدون <code>break</code> — سلوك غريب في البداية ومفيد في التحقق.</p>

<h2>قائمة فهم (list comprehension)</h2>
[[code:py
numbers = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]

print(squares)  # [1, 4, 9, 16, 25, 36]
print(evens)    # [2, 4, 6]
]]
<p>سطر واحد بدل حلقة كاملة. استخدمها عندما تكون العملية بسيطة، وارجع إلى الحلقة العادية إذا احتجت منطقًا معقّدًا.</p>
''',
 'exercises': [
   '<b>تصنيف:</b> اطلب عمرًا من المستخدم واطبع: طفل، مراهق، أو بالغ، مع معالجة الإدخال غير الرقمي بـ <code>try</code> لاحقًا (أو بفحص <code>.isdigit()</code>).',
   '<b>جدول ضرب:</b> اطبع جدول ضرب الرقم 7 من 1 إلى 10 باستخدام حلقة <code>for</code> وf-string.',
   '<b>مجموع:</b> احسب مجموع الأعداد من 1 إلى 100 بحلقة، ثم تحقق من صحة الناتج بالصيغة <code>n*(n+1)/2</code>.',
 ],
 'quiz': [
   {'q': 'ما ناتج range(1, 4)؟', 'options': ['1 2 3 4', '1 2 3', '0 1 2 3', '4'], 'correct': 1, 'explain': 'range يبدأ من البداية وينتهي قبل حد النهاية، فالنتيجة 1 و2 و3.'},
   {'q': 'ما وظيفة enumerate؟', 'options': ['ترتّب قائمة', 'تعطي الرقم والعنصر معًا في الحلقة', 'تحوّل النص إلى رقم', 'تحذف عناصر'], 'correct': 1, 'explain': 'enumerate تعطيك الفهرس والعنصر في كل دورة، فلا تحتاج عدّادًا يدويًا.'},
   {'q': 'أي قيمة تُعتبر False في شرط if؟', 'options': ['"0"', '[] قائمة فارغة', '-1', '"False"'], 'correct': 1, 'explain': 'القوائم والنصوص الفارغة و0 وNone كلها False. أما "0" فنص غير فارغ، أي True.'},
 ],
},
{
 'title': 'القوائم والقواميس',
 'summary': 'أكثر بنيتين استخدامًا في Python: قوائم مرتّبة وقواميس بمفاتيح، مع الإضافة والحذف والترتيب والبحث.',
 'minutes': 18,
 'body': '''
<p>بياناتك الحقيقية ليست متغيّرات متفرقة، بل مجموعات. في Python لديك قائمة (<code>list</code>) للترتيب، وقاموس (<code>dict</code>) للصفات.</p>

<h2>القوائم</h2>
[[code:py
lessons = ["HTML", "CSS", "JS"]

print(lessons[0])       # HTML
print(lessons[-1])      # JS
print(len(lessons))     # 3

lessons.append("Python")   # إضافة في النهاية
lessons.insert(0, "Git")   # إضافة في موضع
lessons.remove("CSS")      # حذف بالقيمة
last = lessons.pop()       # حذف وإرجاع الأخير

print(lessons)             # ['Git', 'HTML', 'JS']
print("JS" in lessons)     # True
print(lessons.index("HTML"))  # 1
]]
<p>القائمة قابلة للتعديل (mutable)، أي أن <code>append</code> تغيّرها في مكانها. هذا يختلف عن النص.</p>

<h2>الترتيب والتقطيع</h2>
[[code:py
scores = [92, 64, 88, 71]

scores.sort()                 # ترتيب تصاعدي في المكان
print(scores)                 # [64, 71, 88, 92]
print(sorted(scores, reverse=True))  # نسخة جديدة تنازليًا

print(scores[1:3])            # [71, 88]
print(scores[:2])             # أول عنصرين
print(scores[::-1])           # معكوسة
]]
<p>الفرق بين <code>sort()</code> و<code>sorted()</code>: الأولى تعدّل القائمة نفسها وترجع <code>None</code>، والثانية ترجع قائمة جديدة. الخطأ الشائع: <code>scores = scores.sort()</code> فيصبح <code>None</code>.</p>

<h2>القواميس</h2>
[[code:py
student = {
    "name": "سارة",
    "age": 21,
    "track": "Python",
}

print(student["name"])        # سارة
print(student.get("city"))    # None بلا خطأ
print(student.get("city", "غير محدد"))

student["city"] = "الزقازيق"   # إضافة
student["age"] = 22            # تعديل
del student["track"]           # حذف

for key, value in student.items():
    print(f"{key}: {value}")
]]
<div class="callout warn"><span class="ic">!</span><div><b>student["x"] مقابل student.get("x")</b><p>المفتاح غير الموجود بالأقواس المربعة يرفع <code>KeyError</code> ويوقف البرنامج. استخدم <code>get</code> عندما يكون المفتاح اختياريًا، أو <code>in</code> للتحقق أولًا.</p></div></div>

<h2>قائمة من القواميس: الشكل الواقعي</h2>
[[code:py
students = [
    {"name": "سارة", "score": 92},
    {"name": "عمر", "score": 64},
    {"name": "ليلى", "score": 88},
]

passed = [s for s in students if s["score"] >= 70]
names = [s["name"] for s in passed]
average = sum(s["score"] for s in students) / len(students)

print(names)                 # ['سارة', 'ليلى']
print(round(average, 1))     # 81.3
]]
<p>هذا هو الشكل الذي ستقابله في كل API وكل ملف بيانات: قائمة من القواميس. إتقان المرور عليها هو نصف العمل.</p>

<h2>المجموعات والصفوف</h2>
[[code:py
tags = {"python", "web", "python"}
print(tags)          # {'python', 'web'} — بلا تكرار

point = (10, 25)     # tuple: ثابت لا يتغير
x, y = point         # تفكيك
]]
<p>المجموعة (<code>set</code>) تلغي التكرار وتجعل البحث فوريًا. والصف (<code>tuple</code>) لقيم ثابتة مثل إحداثيات أو أزواج.</p>
''',
 'exercises': [
   '<b>قائمة تسوّق:</b> أنشئ قائمة بخمس مواد، أضف واحدة، احذف أخرى، واطبعها مرتّبة أبجديًا.',
   '<b>قاموس شخصي:</b> أنشئ قاموسًا ببياناتك (اسم، مدينة، مهارات كقائمة)، واطبعه في أسطر مرتّبة باستخدام <code>.items()</code>.',
   '<b>متوسط الدرجات:</b> من قائمة قواميس لطلاب، اطبع أسماء الناجحين (70+) ومتوسط الدرجات.',
 ],
 'quiz': [
   {'q': 'ما الذي يفعله scores.sort()؟', 'options': ['يرجع قائمة مرتّبة جديدة', 'يرتّب القائمة نفسها ويرجع None', 'يحذف المكرر', 'يعكس القائمة'], 'correct': 1, 'explain': 'sort() تعدّل في المكان وترجع None. استخدم sorted() إن أردت نسخة جديدة.'},
   {'q': 'كيف تتجنّب KeyError عند قراءة مفتاح قد لا يوجد؟', 'options': ['student["x"]', 'student.get("x")', 'student.x', 'student.find("x")'], 'correct': 1, 'explain': 'get ترجع None أو قيمة افتراضية بدل رفع استثناء.'},
   {'q': 'ما الفرق بين list وset؟', 'options': ['لا فرق', 'set لا تسمح بالتكرار ولا تحفظ الترتيب', 'list أسرع دائمًا', 'set للأرقام فقط'], 'correct': 1, 'explain': 'set مجموعة بلا تكرار وبلا ترتيب مضمون، ممتازة لفحص العضوية وإزالة المكرر.'},
 ],
},
]
