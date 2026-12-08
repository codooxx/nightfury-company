from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True


class CompanyProfile(TimeStampedModel):
    name_ar = models.CharField(max_length=200, default="نايت فيوري تكنولوجيز")
    name_en = models.CharField(max_length=200, default="Nightfury Technologies")
    slogan_ar = models.CharField(max_length=240, default="شريكك الرقمي من الفكرة إلى النجاح")
    slogan_en = models.CharField(max_length=240, default="Your Digital Partner")
    description_ar = models.TextField(default="شركة خدمات رقمية متخصصة في تطوير الأنظمة والمواقع والتطبيقات والحلول التقنية.")
    description_en = models.TextField(default="A digital services company building business systems, websites, apps and practical technology solutions.")
    phone = models.CharField(max_length=60, blank=True, default="+249 XXX XXX XXX")
    whatsapp = models.CharField(max_length=60, blank=True, default="+249 XXX XXX XXX")
    email = models.EmailField(blank=True, default="info@nightfury.tech")
    address = models.CharField(max_length=255, blank=True, default="El Obeid, North Kordofan, Sudan")
    registration_number = models.CharField(max_length=100, blank=True, default="يُضاف بعد التسجيل")
    tax_number = models.CharField(max_length=100, blank=True, default="يُضاف عند الاعتماد")
    bank_details = models.TextField(blank=True)
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    currency = models.CharField(max_length=10, default="SDG")

    class Meta:
        verbose_name = "بيانات الشركة"
        verbose_name_plural = "بيانات الشركة"

    def __str__(self):
        return self.name_en


class Service(TimeStampedModel):
    name_ar = models.CharField(max_length=150)
    name_en = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    short_description_ar = models.TextField()
    short_description_en = models.TextField(blank=True)
    icon = models.CharField(max_length=30, default="code")
    starting_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name_ar"]
        verbose_name = "خدمة"
        verbose_name_plural = "الخدمات"

    def __str__(self):
        return self.name_ar


class Client(TimeStampedModel):
    CLIENT_TYPES = [("individual", "فرد"), ("company", "شركة"), ("organization", "منظمة")]
    STATUS = [("active", "نشط"), ("inactive", "غير نشط"), ("prospect", "محتمل")]
    name = models.CharField(max_length=200)
    client_type = models.CharField(max_length=20, choices=CLIENT_TYPES, default="individual")
    contact_person = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=60)
    whatsapp = models.CharField(max_length=60, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="active")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "عميل"
        verbose_name_plural = "العملاء"

    def __str__(self):
        return self.name


class Lead(TimeStampedModel):
    STATUS = [("new", "جديد"), ("contacted", "تم التواصل"), ("qualified", "مؤهل"), ("won", "تم الاتفاق"), ("lost", "مغلق")]
    name = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=60)
    email = models.EmailField(blank=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True)
    message = models.TextField()
    budget = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="new")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "طلب عميل"
        verbose_name_plural = "طلبات العملاء"

    def __str__(self):
        return f"{self.name} - {self.get_status_display()}"


class Project(TimeStampedModel):
    STATUS = [("planning", "تخطيط"), ("active", "قيد التنفيذ"), ("review", "مراجعة"), ("completed", "مكتمل"), ("paused", "متوقف")]
    PRIORITY = [("low", "منخفضة"), ("normal", "عادية"), ("high", "عالية"), ("urgent", "عاجلة")]
    code = models.CharField(max_length=30, unique=True)
    title = models.CharField(max_length=240)
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name="projects")
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="planning")
    priority = models.CharField(max_length=20, choices=PRIORITY, default="normal")
    start_date = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    budget = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    progress = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0)])
    repository_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "مشروع"
        verbose_name_plural = "المشاريع"

    def __str__(self):
        return f"{self.code} - {self.title}"


class ContractTemplate(TimeStampedModel):
    TYPES = [
        ("software", "تطوير نظام"), ("website", "تطوير موقع"), ("mobile", "تطوير تطبيق"),
        ("maintenance", "صيانة ودعم"), ("nda", "سرية معلومات"), ("partnership", "شراكة"),
        ("general", "خدمات عامة"),
    ]
    name = models.CharField(max_length=200)
    contract_type = models.CharField(max_length=30, choices=TYPES)
    body = models.TextField(help_text="يمكن استخدام: {{client_name}} {{project_title}} {{amount}} {{start_date}} {{end_date}}")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "نموذج عقد"
        verbose_name_plural = "نماذج العقود"

    def __str__(self):
        return self.name


class Contract(TimeStampedModel):
    STATUS = [("draft", "مسودة"), ("sent", "مرسل"), ("signed", "موقّع"), ("completed", "مكتمل"), ("cancelled", "ملغي")]
    number = models.CharField(max_length=40, unique=True)
    title = models.CharField(max_length=240)
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name="contracts")
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, related_name="contracts")
    template = models.ForeignKey(ContractTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    body = models.TextField()
    total_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    deposit_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    start_date = models.DateField(default=timezone.localdate)
    end_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="draft")
    client_signed = models.BooleanField(default=False)
    company_signed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "عقد"
        verbose_name_plural = "العقود"

    def __str__(self):
        return f"{self.number} - {self.client}"

    def get_absolute_url(self):
        return reverse("contract_print", args=[self.pk])


class Invoice(TimeStampedModel):
    STATUS = [("draft", "مسودة"), ("issued", "صادرة"), ("partial", "مدفوعة جزئياً"), ("paid", "مدفوعة"), ("overdue", "متأخرة"), ("cancelled", "ملغية")]
    number = models.CharField(max_length=40, unique=True)
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name="invoices")
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True)
    issue_date = models.DateField(default=timezone.localdate)
    due_date = models.DateField(null=True, blank=True)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS, default="draft")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-issue_date", "-created_at"]
        verbose_name = "فاتورة"
        verbose_name_plural = "الفواتير"

    def __str__(self):
        return self.number

    @property
    def total(self):
        return self.subtotal - self.discount + self.tax

    @property
    def paid_amount(self):
        return self.payments.aggregate(s=models.Sum("amount"))["s"] or Decimal("0")

    @property
    def balance(self):
        return self.total - self.paid_amount


class Payment(TimeStampedModel):
    METHODS = [("cash", "نقدي"), ("bank", "تحويل بنكي"), ("wallet", "محفظة إلكترونية"), ("other", "أخرى")]
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=14, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    payment_date = models.DateField(default=timezone.localdate)
    method = models.CharField(max_length=20, choices=METHODS, default="cash")
    reference = models.CharField(max_length=120, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-payment_date"]
        verbose_name = "دفعة"
        verbose_name_plural = "الدفعات"

    def __str__(self):
        return f"{self.invoice.number} - {self.amount}"


class Expense(TimeStampedModel):
    CATEGORIES = [("hosting", "استضافة ونطاق"), ("software", "برامج واشتراكات"), ("marketing", "تسويق"), ("transport", "ترحيل"), ("office", "مكتب"), ("other", "أخرى")]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=30, choices=CATEGORIES, default="other")
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    expense_date = models.DateField(default=timezone.localdate)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-expense_date"]
        verbose_name = "مصروف"
        verbose_name_plural = "المصروفات"

    def __str__(self):
        return self.title


class Task(TimeStampedModel):
    STATUS = [("todo", "جديدة"), ("doing", "قيد التنفيذ"), ("review", "مراجعة"), ("done", "مكتملة")]
    title = models.CharField(max_length=240)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks")
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="todo")
    due_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["status", "due_date"]
        verbose_name = "مهمة"
        verbose_name_plural = "المهام"

    def __str__(self):
        return self.title

