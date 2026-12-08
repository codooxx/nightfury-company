from django import forms
from .models import Client, Lead, Project, Contract, Invoice, Payment, Expense, Task, CompanyProfile

class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "checkbox"
            else:
                field.widget.attrs["class"] = "input"
            if isinstance(field.widget, forms.DateInput):
                field.widget.input_type = "date"

class LeadForm(StyledModelForm):
    class Meta:
        model = Lead
        fields = ["name", "company_name", "phone", "email", "service", "budget", "message"]
        labels = {"name":"الاسم", "company_name":"اسم الجهة", "phone":"الهاتف", "email":"البريد", "service":"الخدمة", "budget":"الميزانية المتوقعة", "message":"تفاصيل الطلب"}

class ClientForm(StyledModelForm):
    class Meta:
        model = Client
        fields = "__all__"

class ProjectForm(StyledModelForm):
    class Meta:
        model = Project
        exclude = ["created_at", "updated_at"]
        widgets = {"start_date": forms.DateInput(), "due_date": forms.DateInput()}

class ContractForm(StyledModelForm):
    class Meta:
        model = Contract
        fields = "__all__"
        widgets = {"start_date": forms.DateInput(), "end_date": forms.DateInput(), "body": forms.Textarea(attrs={"rows": 18})}

class InvoiceForm(StyledModelForm):
    class Meta:
        model = Invoice
        fields = "__all__"
        widgets = {"issue_date": forms.DateInput(), "due_date": forms.DateInput()}

class PaymentForm(StyledModelForm):
    class Meta:
        model = Payment
        fields = "__all__"
        widgets = {"payment_date": forms.DateInput()}

class ExpenseForm(StyledModelForm):
    class Meta:
        model = Expense
        fields = "__all__"
        widgets = {"expense_date": forms.DateInput()}

class TaskForm(StyledModelForm):
    class Meta:
        model = Task
        fields = "__all__"
        widgets = {"due_date": forms.DateInput()}

class CompanyProfileForm(StyledModelForm):
    class Meta:
        model = CompanyProfile
        fields = "__all__"
        exclude = ["created_at", "updated_at"]

