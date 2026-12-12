# -*- coding: utf-8 -*-
LESSONS = [
{
 'title': 'الكائنات والكلاسات',
 'summary': 'ربط البيانات بالسلوك: class و__init__ وself، دوال الكائن، ووراثة بسيطة بلا تعقيد.',
 'minutes': 20,
 'body': '''
<p>القاموس يخزّن صفات، والدالة تنفّذ سلوكًا. الكلاس يجمعهما: شيء واحد له بياناته ودواله. هذا ليس تعقيدًا إضافيًا، بل تنظيم يجعل الكود أقرب إلى الواقع.</p>

<h2>أول كلاس</h2>
[[code:py
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 70

    def summary(self):
        return f"{self.name}: {self.score}"

sara = Student("سارة", 92)
print(sara.name)         # سارة
print(sara.is_passed())  # True
print(sara.summary())    # سارة: 92
]]
<ul>
  <li><code>__init__</code> دالة تُنفَّذ تلقائيًا عند إنشاء الكائن. هي مكان تجهيز البيانات.</li>
  <li><code>self</code> يشير إلى الكائن نفسه. أول معامل في كل دالة داخل الكلاس، ولا تمرّره عند الاستدعاء.</li>
  <li>الكائن الناتج (<code>sara</code>) يحمل بياناته الخاصة: كائن آخر بنفس الكلاس له قيمه المختلفة.</li>
</ul>

<h2>لماذا الكلاس أفضل من قاموس؟</h2>
[[code:py
# بقاموس
student = {"name": "سارة", "score": 92}
# لا أحد يمنعك من كتابة student["scor"] بخطأ إملائي

# بكلاس
sara = Student("سارة", 92)
# sara.scor خطأ واضح، والدوال موجودة مع البيانات
]]
<p>القاموس مرن لكنه أعمى: أي مفتاح تقبله. الكلاس يعرّف الشكل مرة واحدة، فتصبح الأخطاء واضحة، ويكون للبيانات سلوك مرتبط بها.</p>

<h2>تمثيل نصي مقروء</h2>
[[code:py
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"<Student {self.name} ({self.score})>"

    def __repr__(self):
        return f"Student(name={self.name!r}, score={self.score!r})"

print(Student("عمر", 64))   # <Student عمر (64)>
]]
<p><code>__str__</code> للعرض للإنسان، و<code>__repr__</code> للمطوّر عند فحص الكائن. تعريفهما يجعل الطباعة والتصحيح أسهل كثيرًا.</p>

<h2>الوراثة: عندما يكون هناك «نوع من»</h2>
[[code:py
class Course:
    def __init__(self, title, lessons):
        self.title = title
        self.lessons = lessons

    def describe(self):
        return f"{self.title} — {self.lessons} دروس"


class VideoCourse(Course):
    def __init__(self, title, lessons, hours):
        super().__init__(title, lessons)   # استدعِ الأب
        self.hours = hours

    def describe(self):
        return super().describe() + f"، {self.hours} ساعات فيديو"


c = VideoCourse("Python", 8, 4.5)
print(c.describe())   # Python — 8 دروس، 4.5 ساعات فيديو
]]
<p>استخدم الوراثة عندما تقول الجملة «ب هو نوع من أ». وإذا كان الأمر مجرد مشاركة كود، فدالة عادية أو تركيب (كائن داخل كائن) أبسط وأوضح.</p>

<h2>الخصائص المحسوبة</h2>
[[code:py
class Order:
    def __init__(self, items):
        self.items = items   # قائمة أسعار

    @property
    def total(self):
        return sum(self.items)

order = Order([120, 80, 250])
print(order.total)   # 450 — بلا أقواس
]]
<p><code>@property</code> تجعل الدالة تُقرأ كخاصية. مفيدة عندما تكون القيمة محسوبة من بيانات أخرى ولا تريد تخزينها مرتين.</p>
<div class="callout tip"><span class="ic">i</span><div><b>لا تبالغ</b><p>لا تحوّل كل شيء إلى كلاسات. ابدأ بدوال وبيانات بسيطة، وحين تجد نفسك تمرّر نفس الثلاثة متغيّرات معًا في كل دالة، عندها فقط اجمعها في كلاس.</p></div></div>
''',
 'exercises': [
   '<b>كلاس كتاب:</b> أنشئ <code>Book</code> بعنوان ومؤلف وصفحات، ودالة <code>progress(pages_read)</code> ترجع النسبة المئوية.',
   '<b>وراثة:</b> أنشئ <code>AudioBook(Book)</code> يضيف مدة الاستماع، وأعد تعريف دالة وصف قصيرة.',
   '<b>قائمة كائنات:</b> أنشئ خمسة كائنات من كلاسك، وضعها في قائمة، واطبع وصف كل واحد بحلقة.',
 ],
 'quiz': [
   {'q': 'ما وظيفة __init__؟', 'options': ['تحذف الكائن', 'تُنفَّذ تلقائيًا عند إنشاء الكائن لتهيئة بياناته', 'تطبع الكائن', 'تستورد الوحدات'], 'correct': 1, 'explain': '__init__ هي المهيّئ: تُستدعى تلقائيًا عند Student("سارة", 92).'},
   {'q': 'ماذا يمثل self؟', 'options': ['الكلاس نفسه', 'الكائن الحالي', 'المتغيّر العام', 'وحدة النظام'], 'correct': 1, 'explain': 'self مرجع للكائن الذي نعمل عليه، ولهذا لكل كائن بياناته المستقلة.'},
   {'q': 'متى تكون الوراثة خيارًا صحيحًا؟', 'options': ['عندما تريد مشاركة أي كود', 'عندما يكون «ب نوع من أ»', 'عندما يكون الكلاس طويلًا', 'دائمًا'], 'correct': 1, 'explain': 'الوراثة لعلاقة «نوع من». لمشاركة الكود فقط، التركيب أو الدوال أبسط.'},
 ],
},
{
 'title': 'مشروع: أداة مهام في الطرفية',
 'summary': 'نجمع كل ما تعلّمناه: أداة تحفظ مهامك في ملف JSON وتعمل بأوامر مثل add وlist وdone وremove.',
 'minutes': 28,
 'body': '''
<p>هذا المشروع النهائي. لا واجهة رسومية، بل أداة تعمل من الطرفية — وهذا هو الشكل الحقيقي لكثير من الأدوات التي يستخدمها المطوّرون يوميًا. ستستخدم فيها: قواميس، قوائم، دوال، ملفات، JSON، ومعالجة أخطاء.</p>

<h2>ما ستبنيه</h2>
[[code:bash
python3 tasks.py add "مراجعة درس الملفات"
python3 tasks.py list
python3 tasks.py done 1
python3 tasks.py remove 2
]]
<p>المهام تُحفظ في <code>tasks.json</code> بجانب السكربت، فتبقى بعد إغلاق الطرفية.</p>

<h2>الملف كاملًا</h2>
[[code:py tasks.py
import json
import sys
from pathlib import Path

FILE = Path(__file__).parent / "tasks.json"


def load():
    if not FILE.exists():
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("تعذّرت قراءة الملف، سأبدأ بقائمة فارغة.")
        return []


def save(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add(text):
    tasks = load()
    tasks.append({"text": text, "done": False})
    save(tasks)
    print(f"أُضيفت: {text}")


def show():
    tasks = load()
    if not tasks:
        print("لا توجد مهام. أضف واحدة بـ: add \"نص المهمة\"")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "✓" if task["done"] else "•"
        print(f"{i}. {mark} {task['text']}")
    done = sum(1 for t in tasks if t["done"])
    print(f"\n{done} من {len(tasks)} مكتملة")


def mark_done(index):
    tasks = load()
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        save(tasks)
        print("تم وضع علامة الإنجاز.")
    else:
        print("رقم غير موجود. استخدم list لمعرفة الأرقام.")


def remove(index):
    tasks = load()
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        save(tasks)
        print(f"حُذفت: {removed['text']}")
    else:
        print("رقم غير موجود.")


def main():
    args = sys.argv[1:]
    if not args:
        print("الأوامر: add \\"نص\\" | list | done رقم | remove رقم")
        return

    command = args[0]
    if command == "add":
        if len(args) < 2:
            print("اكتب نص المهمة بعد add")
            return
        add(" ".join(args[1:]))
    elif command == "list":
        show()
    elif command == "done" and len(args) == 2:
        mark_done(int(args[1]))
    elif command == "remove" and len(args) == 2:
        remove(int(args[1]))
    else:
        print("أمر غير معروف. جرّب: add | list | done | remove")


if __name__ == "__main__":
    main()
]]
<p>لاحظ سطر <code>if __name__ == "__main__"</code>: يعني «نفّذ main فقط عندما يُشغَّل هذا الملف مباشرة»، لا عندما يُستورد من ملف آخر. هذا عُرف قياسي في Python.</p>

<h2>لماذا كُتب بهذا الشكل؟</h2>
<ul>
  <li><strong>دالة لكل أمر:</strong> كل وظيفة معزولة، يمكن اختبارها وتعديلها وحدها.</li>
  <li><strong>load وsave منفصلتان:</strong> كل تفاصيل التخزين في مكانين فقط. لو أردت تغيير التخزين إلى قاعدة بيانات لاحقًا، تعدّل هنا فقط.</li>
  <li><strong>معالجة الملف التالف:</strong> لو تلف JSON، تبدأ بقائمة فارغة بدل أن تنهار.</li>
  <li><strong>رسائل واضحة:</strong> كل خطأ إدخال يقول للمستخدم ما يفعله الآن.</li>
</ul>

<h2>توسعات تحدّي</h2>
<p>جرّب إضافة واحدة من هذه بنفسك — كل واحدة تعلّمك شيئًا جديدًا:</p>
<ul>
  <li>أمر <code>clear</code> يحذف المكتملة فقط.</li>
  <li>تاريخ إضافة لكل مهمة بـ <code>datetime</code>، وطبعه في <code>list</code>.</li>
  <li>أمر <code>search كلمة</code> يبحث في نصوص المهام.</li>
  <li>ترتيب المهام: غير المكتملة أولًا.</li>
</ul>
<div class="callout tip"><span class="ic">i</span><div><b>ما بعد هذه الدورة</b><p>أصبحت تعرف اللغة والمنطق والأدوات. الخطوة التالية: <code>requests</code> للتعامل مع واجهات الويب، ثم <code>pandas</code> للبيانات، ثم إطار مثل FastAPI لبناء خدمة. لكن الأساس الذي بنيته الآن هو ما يجعل كل هذا مفهومًا.</p></div></div>
''',
 'exercises': [
   '<b>شغّل الأداة:</b> أنشئ الملف، وأضف ثلاث مهام، ثم اطبع القائمة، وضع علامة إنجاز على واحدة، واحذف أخرى. افتح <code>tasks.json</code> واقرأه.',
   '<b>أضف أمرًا:</b> أضف أمر <code>clear</code> يحذف المهام المكتملة فقط، واختبره.',
   '<b>تعامل مع خطأ:</b> شغّل <code>done abc</code> ولاحظ انهيار البرنامج بسبب <code>int()</code>. أصلحه بـ try/except ورسالة واضحة.',
 ],
 'quiz': [
   {'q': 'ما وظيفة if __name__ == "__main__"؟', 'options': ['تعريف الدالة main', 'تنفيذ main فقط عند تشغيل الملف مباشرة', 'استيراد مكتبة', 'إغلاق البرنامج'], 'correct': 1, 'explain': 'تمنع تنفيذ الكود عند استيراد الملف كوحدة من ملف آخر.'},
   {'q': 'لماذا نحفظ المهام في JSON؟', 'options': ['لأنه أسرع من النص', 'لأنه صيغة نصية يمكن قراءتها وإعادة تحميلها كبيانات', 'لأن Python لا تقرأ غير JSON', 'لأنه يضغط الملف'], 'correct': 1, 'explain': 'JSON يحفظ البنية (قائمة قواميس) ويُقرأ بـ json.load بسهولة.'},
   {'q': 'ماذا يحدث عند تلف ملف JSON؟', 'options': ['يُحذف تلقائيًا', 'يرفع JSONDecodeError، ولهذا نلتقطه ونبدأ بقائمة فارغة', 'يتجاهله Python بصمت', 'يعيد الملف لقيمته السابقة'], 'correct': 1, 'explain': 'json.load يرفع استثناء عند التلف، ومعالجته تجعل الأداة صامدة.'},
 ],
},
]
