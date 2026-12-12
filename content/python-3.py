# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'الدوال والوحدات',
 'summary': 'تعريف الدوال، المعاملات الافتراضية، return المتعدد، ثم تقسيم برنامجك إلى ملفات ووحدات واستخدام مكتبة قياسية.',
 'minutes': 18,
 'body': '''
<p>الدالة قطعة كود لها اسم وتفعل شيئًا واحدًا. عندما يبدأ سكربتك بالتضخم، الحل ليس مزيدًا من الحلقات، بل دوال صغيرة تُستدعى بترتيب واضح.</p>

<h2>التعريف والاستدعاء</h2>
[[code:py
def greet(name):
    return f"مرحبًا {name}"

message = greet("إسلام")
print(message)
]]
<p>الدالة التي لا تحتوي <code>return</code> ترجع <code>None</code>. وهذا سبب شائع لظهور None في مكان لا تتوقعه.</p>

<h2>معاملات افتراضية ومسمّاة</h2>
[[code:py
def price_after_tax(price, rate=0.14):
    return round(price * (1 + rate), 2)

print(price_after_tax(100))        # 114.0
print(price_after_tax(100, 0.1))   # 110.0
print(price_after_tax(rate=0.05, price=200))  # 210.0
]]
<p>المعاملات المسمّاة تجعل الاستدعاء مقروءًا، وتمنع الخطأ عندما يكون للدالة أكثر من معامل من نفس النوع.</p>
<div class="callout warn"><span class="ic">!</span><div><b>لا تضع قيمة افتراضية قابلة للتغيير</b><p><code>def add(item, items=[])</code> خطأ شهير: القائمة تُنشأ مرة واحدة وتُشارك بين كل الاستدعاءات، فتكبر بلا سبب. اكتب <code>items=None</code> ثم <code>if items is None: items = []</code>.</p></div></div>

<h2>return أكثر من قيمة</h2>
[[code:py
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 9, 1, 7])
print(low, high)   # 1 9
]]
<p>عمليًا ترجع الدالة صفًا (tuple) يُفكَّك مباشرة. استخدمها عندما تكون القيمتان مرتبطتين فعلًا.</p>

<h2>وسائط مرنة</h2>
[[code:py
def total(*prices):
    return sum(prices)

print(total(10, 20, 30))   # 60

def profile(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

profile(name="سارة", city="القاهرة")
]]
<p><code>*args</code> تجمع الوسائط في صف، و<code>**kwargs</code> تجمعها في قاموس. تحتاجها عند كتابة دوال عامة أو أغلفة، لا في كل دالة.</p>

<h2>الوحدات: import</h2>
[[code:py
import math
from datetime import date
import random

print(math.sqrt(144))         # 12.0
print(date.today())
print(random.choice(["أ", "ب", "ج"]))
]]
<p>هذه هي المكتبة القياسية: مئات الوحدات المثبّتة مع Python. قبل أن تكتب شيئًا من الصفر، ابحث: غالبًا موجود.</p>

<h2>ملفاتك كوحدات</h2>
<p>أنشئ <code>helpers.py</code> فيه دوالك، ثم استوردها في <code>main.py</code>:</p>
[[code:py helpers.py
def format_price(amount):
    return f"{amount:,.2f} جنيهًا"

def is_valid_email(text):
    return "@" in text and "." in text.split("@")[-1]
]]
[[code:py main.py
from helpers import format_price, is_valid_email

print(format_price(12500))         # 12,500.00 جنيهًا
print(is_valid_email("a@b.com"))   # True
]]
<p>هذا أول خطوة حقيقية في تنظيم المشاريع: ملف واحد للمنطق، وملف للتشغيل. وسيأتي وقت تحتاج فيه حزمة كاملة من عدة ملفات، والفكرة نفسها.</p>
''',
 'exercises': [
   '<b>دالة سعر:</b> اكتب <code>price_after_tax(price, rate=0.14)</code> ترجع الناتج مقرّبًا بمنزلتين، واطبعه لثلاث قيم.',
   '<b>دالة تحقق:</b> اكتب <code>is_valid_email</code> ترجع True/False، واختبرها بثلاث حالات صحيحة وثلاث خاطئة.',
   '<b>وحدة:</b> انقل دوالك إلى <code>helpers.py</code> واستوردها في <code>main.py</code>، ثم شغّل main فقط.',
 ],
 'quiz': [
   {'q': 'ماذا ترجع دالة بلا return؟', 'options': ['0', 'None', 'خطأ', 'نص فارغ'], 'correct': 1, 'explain': 'الدوال في Python ترجع None افتراضيًا إذا لم تحدد قيمة إرجاع.'},
   {'q': 'لماذا نكتب items=None بدل items=[] كقيمة افتراضية؟', 'options': ['لأن القائمة لا تعمل كمعامل', 'لأن القائمة الافتراضية تُنشأ مرة واحدة وتُشارك بين الاستدعاءات', 'لأن None أسرع', 'لأن [] غير مسموح في التعريف'], 'correct': 1, 'explain': 'القيم الافتراضية تُقيَّم مرة واحدة عند تعريف الدالة، فتتراكم فيها البيانات.'},
   {'q': 'كيف تستورد دالة من ملف helpers.py؟', 'options': ['include helpers', 'from helpers import function_name', 'import helpers.function', 'load helpers'], 'correct': 1, 'explain': 'from helpers import x تستورد الدالة مباشرة، أو import helpers ثم helpers.x.'},
 ],
},
{
 'title': 'الملفات والأخطاء',
 'summary': 'قراءة وكتابة ملفات نصية بأمان، ومعالجة الأخطاء بـ try/except بدل انهيار البرنامج.',
 'minutes': 18,
 'body': '''
<p>كل برنامج حقيقي يتعامل مع ملفات أو مدخلات لا تتحكم فيها. ومعنى «لا تتحكم» أن الأخطاء ستحدث: ملف مفقود، سطر مشوّه، مستخدم يكتب نصًا بدل رقم. المهارة هي توقّعها.</p>

<h2>قراءة ملف</h2>
[[code:py
with open("notes.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(content)
]]
<p><code>with</code> يغلق الملف تلقائيًا حتى لو حدث خطأ داخله. لا تستخدم <code>f = open(...)</code> ثم <code>f.close()</code> يدويًا: ستنسى الإغلاق يومًا ما.</p>

<h2>سطرًا بسطر</h2>
[[code:py
with open("tasks.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
]]
<p><code>strip()</code> ضروري: كل سطر يأتي معه <code>\n</code> في نهايته، ومقارنة نص فيه سطر جديد بمفتاح ستكون خاطئة دائمًا.</p>

<h2>الكتابة</h2>
[[code:py
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("تم تشغيل البرنامج\\n")
]]
<ul>
  <li><code>"r"</code> قراءة، <code>"w"</code> كتابة (تمسح الملف أولًا!)، <code>"a"</code> إضافة في النهاية.</li>
  <li>وضع <code>"w"</code> يمسح كل شيء. إذا أردت الإضافة، استخدم <code>"a"</code>.</li>
  <li><code>encoding="utf-8"</code> ضروري للنصوص العربية، وإلا حصلت على رموز مشوّهة على ويندوز.</li>
</ul>

<h2>try / except</h2>
[[code:py
try:
    age = int(input("عمرك؟ "))
    print(f"بعد 5 سنوات: {age + 5}")
except ValueError:
    print("هذا ليس رقمًا. أدخل عددًا صحيحًا.")
]]
<p>البرنامج لا ينهار، بل يشرح المشكلة ويكمل. هذا هو الفرق بين سكربت للتجربة وبرنامج يستخدمه إنسان.</p>

<h2>أخطاء محددة لا عامة</h2>
[[code:py
try:
    with open("data.json", "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print("الملف غير موجود، سأبدأ بقائمة فارغة")
    text = "[]"
except PermissionError:
    print("لا أملك صلاحية قراءة الملف")
    text = "[]"
]]
<p>التقاط <code>except Exception</code> لكل شيء يخفي أخطاءك البرمجية الحقيقية، ويجعل التشخيص مستحيلًا. التقط ما تتوقعه فقط.</p>
<div class="callout"><span class="ic">!</span><div><b>else وfinally</b><p><code>else</code> بعد <code>try</code> تُنفَّذ إذا لم يحدث خطأ، و<code>finally</code> تُنفَّذ دائمًا (للتنظيف). ستراهما في الكود الجاهز كثيرًا.</p></div></div>

<h2>مسار الملفات</h2>
[[code:py
from pathlib import Path

base = Path(__file__).parent       # مجلد السكربت نفسه
file = base / "data" / "tasks.json"

print(file.exists())
]]
<p>المسار النسبي يعتمد على مجلد التشغيل، لا على مجلد السكربت — وهذا سبب «الملف موجود لكنه يقول غير موجود». <code>Path(__file__).parent</code> يحلّ المشكلة نهائيًا.</p>
''',
 'exercises': [
   '<b>ملاحظات:</b> اكتب سكربتًا يطلب ملاحظة ويضيفها إلى <code>notes.txt</code>، ثم اطبع كل الملاحظات عند التشغيل.',
   '<b>تحقق من الإدخال:</b> اطلب رقمًا وكرّر الطلب حتى يُدخل المستخدم رقمًا صحيحًا (حلقة + try/except).',
   '<b>ملف مفقود:</b> حاول قراءة ملف غير موجود، والتقط <code>FileNotFoundError</code> واطبع رسالة واضحة بدل الانهيار.',
 ],
 'quiz': [
   {'q': 'ماذا يفعل وضع "w" عند فتح ملف؟', 'options': ['يقرأ الملف', 'يضيف في نهاية الملف', 'يمسح محتوى الملف ويكتب من جديد', 'يفتح الملف للقراءة فقط'], 'correct': 2, 'explain': 'w يفرّغ الملف. للإضافة استخدم a، وللقراءة r.'},
   {'q': 'لماذا نستخدم with open(...)؟', 'options': ['لأنه أسرع', 'لأنه يغلق الملف تلقائيًا حتى عند حدوث خطأ', 'لأنه يمنع الأخطاء', 'لأنه يضغط الملف'], 'correct': 1, 'explain': 'with يضمن الإغلاق في كل الحالات، فلا تبقى الملفات مفتوحة.'},
   {'q': 'لماذا نتجنّب except Exception العام؟', 'options': ['لأنه لا يعمل', 'لأنه يخفي الأخطاء الحقيقية ويمنع التشخيص', 'لأنه بطيء', 'لأنه يحذف الملفات'], 'correct': 1, 'explain': 'التقاط كل شيء يخفي أخطاءك البرمجية، فيصبح العثور على السبب أصعب.'},
 ],
},
]
