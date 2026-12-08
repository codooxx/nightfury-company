from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.shared import Cm, Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = Path(__file__).parent / "documents"
OUT.mkdir(exist_ok=True)
PURPLE = "762CDD"
DARK = "11131B"
LIGHT = "F1EBFA"

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), fill); tc_pr.append(shd)

def rtl(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    bidi = OxmlElement("w:bidi"); bidi.set(qn("w:val"), "1"); p_pr.append(bidi)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT

def set_cell_text(cell, text, bold=False, color=None):
    cell.text = ""
    p = cell.paragraphs[0]; rtl(p)
    r = p.add_run(str(text)); r.bold = bold; r.font.name = "Arial"; r.font.size = Pt(9)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def base_doc(title, subtitle="نموذج قابل للتعديل"):
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(1.35); sec.bottom_margin = Cm(1.35); sec.left_margin = Cm(1.6); sec.right_margin = Cm(1.6)
    styles = doc.styles
    styles["Normal"].font.name = "Arial"; styles["Normal"].font.size = Pt(9)
    styles["Normal"].paragraph_format.space_after = Pt(0)
    styles["Normal"].paragraph_format.line_spacing = 1.0
    styles["Title"].font.name = "Arial"; styles["Title"].font.size = Pt(16); styles["Title"].font.bold = True
    for border in styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")
    table = doc.add_table(rows=1, cols=2); table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.columns[0].width = Cm(9); table.columns[1].width = Cm(8)
    set_cell_text(table.cell(0,0), "NIGHTFURY\nTECHNOLOGIES", True, PURPLE)
    set_cell_text(table.cell(0,1), "نايت فيوري تكنولوجيز\nشريكك الرقمي", True, DARK)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
    p = doc.add_paragraph(style="Title"); rtl(p); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run(title)
    p = doc.add_paragraph(); rtl(p); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(subtitle); r.font.color.rgb = RGBColor(100,100,100); r.italic = True
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
    return doc

def add_heading(doc, text, level=1):
    p = doc.add_paragraph(); rtl(p)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12 if level == 1 else 10); r.font.color.rgb = RGBColor.from_string(PURPLE if level == 1 else DARK)
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    return p

def add_p(doc, text, bold_label=None):
    p = doc.add_paragraph(); rtl(p)
    if bold_label and text.startswith(bold_label):
        p.add_run(bold_label).bold = True; p.add_run(text[len(bold_label):])
    else: p.add_run(text)
    p.paragraph_format.space_after = Pt(3); p.paragraph_format.line_spacing = 1.05
    return p

def add_fields(doc, rows):
    t = doc.add_table(rows=0, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.style = "Table Grid"
    for label, value in rows:
        cells = t.add_row().cells; set_cell_text(cells[0], label, True); shade(cells[0], LIGHT); set_cell_text(cells[1], value)
    return t

def signature(doc, left="الطرف الأول: Nightfury Technologies", right="الطرف الثاني: العميل"):
    t = doc.add_table(rows=1, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    trPr = t.rows[0]._tr.get_or_add_trPr(); cant_split = OxmlElement("w:cantSplit"); trPr.append(cant_split)
    set_cell_text(t.cell(0,0), left + "\n\nالاسم: __________________\nالتوقيع والختم: __________________\nالتاريخ: ____ / ____ / ______", True)
    set_cell_text(t.cell(0,1), right + "\n\nالاسم: __________________\nالتوقيع: __________________\nالتاريخ: ____ / ____ / ______", True)

def footer(doc):
    sec = doc.sections[0]
    p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Nightfury Technologies — info@nightfury.tech — +249 XXX XXX XXX")
    r.font.size = Pt(8); r.font.color.rgb = RGBColor(100,100,100)

def save(doc, filename):
    footer(doc); doc.save(OUT / filename)

def company_profile():
    d = base_doc("الملف التعريفي للشركة", "Company Profile")
    add_heading(d,"من نحن"); add_p(d,"Nightfury Technologies شركة خدمات رقمية سودانية مقرها مدينة الأبيض، تقدم حلولاً تقنية عملية للأفراد والشركات والمؤسسات في السودان وخارجه.")
    add_heading(d,"رؤيتنا"); add_p(d,"أن نصبح شريكاً تقنياً موثوقاً للأعمال عبر حلول عالية الجودة، سهلة الاستخدام وقابلة للتوسع.")
    add_heading(d,"رسالتنا"); add_p(d,"نحوّل تحديات العمل اليومية إلى أنظمة ومواقع وتطبيقات واضحة تساعد العملاء على توفير الوقت وتقليل الأخطاء والنمو بثقة.")
    add_heading(d,"خدماتنا")
    for item in ["أنظمة إدارة الأعمال: الصيدليات، العيادات، المبيعات، المخزون والحسابات.","المواقع الإلكترونية والمتاجر والمنصات.","تطبيقات Android والحلول السحابية.","تصميم الهوية وواجهات المستخدم.","الدعم والصيانة والنسخ الاحتياطي.","الاستشارات والتحول الرقمي."]: add_p(d,"• "+item)
    add_heading(d,"طريقة العمل")
    for i,item in enumerate(["جلسة فهم وتحليل أولي.","عرض فني ومالي ونطاق واضح.","تصميم واعتماد قبل التطوير.","تنفيذ مرحلي مع تقارير تقدم.","اختبار وتسليم وتدريب.","دعم وصيانة بعد الإطلاق."],1): add_p(d,f"{i}. {item}")
    add_heading(d,"بيانات الشركة"); add_fields(d,[("الاسم التجاري","Nightfury Technologies"),("الاسم بالعربية","نايت فيوري تكنولوجيز"),("الموقع","الأبيض، شمال كردفان، السودان"),("الهاتف","+249 XXX XXX XXX"),("البريد","info@nightfury.tech"),("رقم التسجيل","يُستكمل بعد التسجيل الرسمي"),("الرقم الضريبي","يُستكمل عند الاعتماد")])
    save(d,"01_Nightfury_Company_Profile_AR.docx")

def proposal():
    d=base_doc("عرض فني ومالي", "مقترح مبدئي لتنفيذ مشروع رقمي")
    add_fields(d,[("رقم العرض","NF-Q-____"),("التاريخ","____ / ____ / ______"),("اسم العميل","____________________________"),("اسم المشروع","____________________________"),("مدة صلاحية العرض","15 يوماً")])
    add_heading(d,"ملخص الاحتياج"); add_p(d,"[اكتب هنا المشكلة التي يريد العميل حلها والنتيجة المطلوبة.]")
    add_heading(d,"نطاق العمل");
    for x in ["التحليل وجمع المتطلبات.","تصميم الواجهات وتجربة الاستخدام.","التطوير والاختبار.","إدخال بيانات أولية حسب الاتفاق.","التدريب والتسليم."]: add_p(d,"• "+x)
    add_heading(d,"المخرجات"); add_p(d,"[قائمة النظام أو الصفحات أو التطبيقات والملفات التي سيتم تسليمها.]")
    add_heading(d,"الجدول الزمني"); add_fields(d,[("المرحلة الأولى","____ يوم"),("المرحلة الثانية","____ يوم"),("الاختبار والتسليم","____ يوم"),("الإجمالي المتوقع","____ يوم عمل")])
    add_heading(d,"التكلفة والدفعات"); add_fields(d,[("القيمة الإجمالية","____________ SDG / USD"),("الدفعة المقدمة","____% عند التوقيع"),("الدفعة الثانية","____% عند اعتماد المرحلة"),("الدفعة الأخيرة","____% عند التسليم")])
    add_heading(d,"افتراضات واستثناءات"); add_p(d,"أي وظيفة غير مذكورة في نطاق العمل تُعامل كطلب تغيير مستقل. رسوم الاستضافة والنطاق والخدمات الخارجية لا تدخل في السعر إلا إذا وردت صراحة.")
    signature(d,"مقدم العرض: Nightfury Technologies","اعتماد العميل")
    save(d,"02_Technical_Financial_Proposal_AR.docx")

def quotation_invoice_receipt():
    for kind,title,filename in [("quotation","عرض سعر","03_Quotation_AR.docx"),("invoice","فاتورة خدمات","04_Service_Invoice_AR.docx"),("receipt","إيصال استلام","05_Payment_Receipt_AR.docx")]:
        d=base_doc(title)
        add_fields(d,[("الرقم","NF-____"),("التاريخ","____ / ____ / ______"),("العميل","____________________________"),("الهاتف","____________________________"),("المشروع","____________________________")])
        t=d.add_table(rows=1,cols=4); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
        for c,text in zip(t.rows[0].cells,["البيان","الكمية","سعر الوحدة","الإجمالي"]): set_cell_text(c,text,True,"FFFFFF"); shade(c,PURPLE)
        for _ in range(5):
            cells=t.add_row().cells
            for c in cells: set_cell_text(c,"________________")
        add_fields(d,[("المجموع الفرعي","____________"),("الخصم","____________"),("الضريبة","____________"),("الإجمالي النهائي","____________"),("المدفوع","____________"),("المتبقي","____________")])
        add_p(d,"ملاحظات: ____________________________________________________________________")
        signature(d,"مسؤول Nightfury","العميل / المستلم")
        save(d,filename)

CLAUSES={
"06_Software_Development_Contract_AR.docx":("عقد تطوير نظام برمجي",["موضوع العقد: تطوير نظام برمجي وفق نطاق العمل والملحق الفني المعتمد.","نطاق العمل: يلتزم الطرف الأول بالتحليل والتصميم والتطوير والاختبار والتسليم. لا تدخل أي إضافة غير مكتوبة ضمن القيمة الأساسية.","التزامات العميل: توفير البيانات والملاحظات والاعتمادات وتعيين شخص مفوض للتواصل.","المقابل المالي: تُدفع الدفعات حسب المراحل المحددة، ولا تنتقل الملكية النهائية قبل السداد الكامل.","طلبات التغيير: أي تغيير جوهري في النطاق يوثق كتابياً مع أثره على التكلفة والمدة.","الملكية الفكرية: تنتقل ملكية المخرجات المخصصة بعد السداد، وتبقى الأدوات والمكونات العامة السابقة ملكاً لمطورها.","السرية والبيانات: يحمي الطرفان المعلومات غير العامة ويقصران استخدامها على المشروع.","القبول والضمان: للعميل سبعة أيام عمل لمراجعة كل مرحلة. يشمل الضمان إصلاح الأخطاء المخالفة للنطاق لمدة ثلاثين يوماً بعد التسليم.","الإنهاء: يجوز الإنهاء بإشعار مكتوب وتستحق قيمة الأعمال المنجزة والمصروفات المعتمدة.","النزاعات: يبدأ الحل بالتفاوض الودي ثم الجهة القضائية والقانون المحددان في النسخة النهائية."]),
"07_Website_Development_Contract_AR.docx":("عقد تصميم وتطوير موقع",["موضوع العقد: تصميم وتطوير موقع متجاوب وفق الصفحات والوظائف في العرض المعتمد.","المحتوى: يزوّد العميل النصوص والصور والشعار ويتحمل مسؤولية حقوق استخدامها.","التعديلات: تشمل القيمة جولتي تعديلات على التصميم قبل الاعتماد؛ وما زاد يسعر منفصلاً.","المدة: تبدأ بعد استلام الدفعة المقدمة وكامل المحتوى المطلوب.","النطاق والاستضافة: رسوم النطاق والاستضافة والتجديدات لا تدخل إلا إذا ذكرت صراحة.","الملكية: تنتقل ملكية التصميم والشفرة المخصصة بعد السداد الكامل، مع مراعاة تراخيص الجهات الخارجية.","القبول: يراجع العميل النسخة التجريبية خلال سبعة أيام عمل ويرسل ملاحظاته مجمعة.","الضمان: إصلاح الأخطاء البرمجية ضمن النطاق لمدة ثلاثين يوماً من التسليم."]),
"08_Mobile_App_Contract_AR.docx":("عقد تطوير تطبيق هاتف",["موضوع العقد: تحليل وتصميم وتطوير تطبيق للمنصات والوظائف المحددة في الملحق.","الحسابات الخارجية: لا تشمل القيمة رسوم المتاجر أو الرسائل أو الخرائط أو الاستضافة إلا بنص صريح.","اعتماد التصميم: يعتمد العميل الواجهات قبل البرمجة، وأي تعديل جوهري لاحق طلب تغيير.","النشر: يخضع التطبيق لمراجعة المتجر، ويلتزم المطور بمعالجة الملاحظات الفنية المعقولة ضمن النطاق دون ضمان قرار المتجر.","الأمان والخصوصية: يحدد الطرفان البيانات التي يجمعها التطبيق وسياسة الاحتفاظ بها وصلاحيات الوصول.","الملكية والضمان: تنتقل الشفرة المخصصة بعد السداد الكامل، ويشمل الضمان إصلاح الأخطاء ثلاثين يوماً."]),
"09_Maintenance_Support_Agreement_AR.docx":("اتفاقية الصيانة والدعم",["الخدمة: مراقبة الأعطال والنسخ الاحتياطي والتحديثات وإصلاح الأخطاء وفق ملحق مستوى الخدمة.","ساعات الدعم: ____________________. قناة البلاغات المعتمدة: ____________________.","الأولوية والاستجابة: الأعطال الحرجة خلال ____ ساعة، العالية خلال ____، والعادية خلال ____.","الاستثناءات: لا تشمل المزايا الجديدة أو أعطال طرف ثالث أو الاستخدام المخالف أو الأجهزة غير المشمولة.","المقابل: تدفع الرسوم مقدماً كل شهر / ربع سنة / سنة حسب الاختيار.","الإنهاء: إشعار مكتوب قبل ثلاثين يوماً مع تسوية المستحقات وتسليم نسخة البيانات المتفق عليها."]),
"10_Mutual_NDA_AR.docx":("اتفاقية سرية معلومات متبادلة",["الغرض: تقييم أو تنفيذ مشروع رقمي بين الطرفين.","المعلومات السرية: كل معلومة فنية أو تجارية أو مالية غير متاحة للعامة ويكشفها أحد الطرفين للآخر.","الاستخدام: تستخدم المعلومات فقط للغرض ويقتصر الاطلاع على من يحتاجها ويلتزم بسرية مماثلة.","الاستثناءات: المعلومات العامة دون مخالفة، أو المعلومة مسبقاً بصورة مشروعة، أو المطلوبة بأمر قانوني.","الإعادة والحذف: تعاد أو تحذف المعلومات عند الطلب، باستثناء النسخ المطلوبة نظاماً أو النسخ الاحتياطية المؤمنة.","المدة: يستمر الالتزام ثلاث سنوات بعد انتهاء العلاقة ما لم يُتفق على غير ذلك."]),
"11_Partnership_MOU_AR.docx":("مذكرة تفاهم وشراكة مبدئية",["الغرض: تنظيم تعاون الطرفين في تسويق أو تنفيذ الخدمات الرقمية.","المشاريع: يحدد كل مشروع في ملحق مستقل يوضح الأدوار والتكلفة ونسبة العائد.","السلطة: لا يجوز لأي طرف إلزام الآخر أمام عميل أو مورد دون تفويض مكتوب.","الملكية: تبقى الأصول السابقة لكل طرف له، وتحدد ملكية المخرجات المشتركة في ملحق المشروع.","الشفافية المالية: تسجل الإيرادات والمصروفات وتتاح مستنداتها للطرفين.","العملاء والسرية: تحمى بيانات العملاء ولا يتم تجاوز الطرف مقدم العلاقة خلال المشروع.","الطبيعة القانونية: لا تنشئ المذكرة شركة مستقلة ما لم يتم تسجيلها بعقد منفصل."]),
}

def contracts():
    for filename,(title,clauses) in CLAUSES.items():
        d=base_doc(title,"مسودة مبدئية للمراجعة القانونية قبل التوقيع")
        add_fields(d,[("رقم العقد","NF-C-____"),("التاريخ","____ / ____ / ______"),("الطرف الأول","Nightfury Technologies — بيانات التسجيل تستكمل"),("الطرف الثاني","____________________________"),("المشروع","____________________________"),("القيمة","____________________________"),("المدة","من __________ إلى __________")])
        add_p(d,"بعد أن أقر الطرفان بأهليتهما للتعاقد، اتفقا على البنود الآتية:")
        for i,c in enumerate(clauses,1): add_heading(d,f"المادة {i}",2); add_p(d,c)
        add_heading(d,"أحكام عامة",2); add_p(d,"يمثل هذا العقد وملحقاته كامل الاتفاق. لا يكون أي تعديل نافذاً إلا إذا كان مكتوباً وموقعاً. إذا تعذر تنفيذ بند يبقى باقي العقد نافذاً.")
        signature(d); save(d,filename)

def handover():
    d=base_doc("محضر استلام وتسليم مشروع")
    add_fields(d,[("رقم المحضر","NF-H-____"),("المشروع","____________________________"),("العميل","____________________________"),("تاريخ التسليم","____ / ____ / ______"),("الإصدار","____________________________")])
    add_heading(d,"المخرجات المسلمة")
    for x in ["نسخة النظام / الموقع / التطبيق.","حسابات الدخول وصلاحيات الإدارة.","نسخة قاعدة البيانات أو البيانات الأولية.","دليل التشغيل والاستخدام.","ملفات المصدر وفق شروط العقد.","بيانات الاستضافة والنطاق إن وجدت."]: add_p(d,"☐ "+x)
    add_heading(d,"حالة القبول"); add_p(d,"☐ قبول نهائي    ☐ قبول مشروط بالملاحظات المرفقة    ☐ استلام للمراجعة حتى تاريخ __________")
    add_heading(d,"الملاحظات"); add_p(d,"________________________________________________________________________________\n________________________________________________________________________________\n________________________________________________________________________________")
    add_p(d,"يقر العميل باستلام العناصر المحددة أعلاه، ولا يخل هذا المحضر بالتزامات الضمان والصيانة المنصوص عليها في العقد.")
    signature(d,"المسلّم: Nightfury Technologies","المستلم: العميل")
    save(d,"12_Project_Handover_AR.docx")

if __name__ == "__main__":
    company_profile(); proposal(); quotation_invoice_receipt(); contracts(); handover()
    print(f"Created {len(list(OUT.glob('*.docx')))} documents in {OUT}")

