from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db.models import Sum
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST
from .forms import ClientForm, LeadForm, ProjectForm, ContractForm, InvoiceForm, PaymentForm, ExpenseForm, TaskForm, CompanyProfileForm
from .models import CompanyProfile, Service, Client, Lead, Project, Contract, Invoice, Payment, Expense, Task


class NightfuryLoginView(LoginView):
    template_name = "auth/login.html"
    redirect_authenticated_user = True

def logout_view(request):
    logout(request)
    return redirect("home")

def health(request):
    return JsonResponse({"status": "ok", "service": "nightfury-company"})

def home(request):
    return render(request, "public/home.html", {"services": Service.objects.filter(is_active=True)[:6]})

def services(request):
    return render(request, "public/services.html", {"services": Service.objects.filter(is_active=True)})

def about(request):
    return render(request, "public/about.html")

def quote_request(request):
    form = LeadForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم استلام طلبك بنجاح. سنتواصل معك قريباً.")
        return redirect("quote_request")
    return render(request, "public/contact.html", {"form": form})

@login_required
def dashboard(request):
    income = Payment.objects.aggregate(v=Sum("amount"))["v"] or Decimal("0")
    expenses = Expense.objects.aggregate(v=Sum("amount"))["v"] or Decimal("0")
    context = {
        "clients_count": Client.objects.count(), "projects_count": Project.objects.count(),
        "active_projects": Project.objects.filter(status="active").count(),
        "contracts_count": Contract.objects.count(), "new_leads": Lead.objects.filter(status="new").count(),
        "income": income, "expenses_total": expenses, "net": income - expenses,
        "recent_projects": Project.objects.select_related("client")[:6],
        "recent_leads": Lead.objects.select_related("service")[:6],
        "upcoming_tasks": Task.objects.exclude(status="done").select_related("project")[:8],
    }
    return render(request, "dashboard/index.html", context)

ENTITY_MAP = {
    "clients": (Client, ClientForm, "العملاء"), "leads": (Lead, None, "طلبات العملاء"),
    "projects": (Project, ProjectForm, "المشاريع"), "contracts": (Contract, ContractForm, "العقود"),
    "invoices": (Invoice, InvoiceForm, "الفواتير"), "payments": (Payment, PaymentForm, "الدفعات"),
    "expenses": (Expense, ExpenseForm, "المصروفات"), "tasks": (Task, TaskForm, "المهام"),
}

def get_entity(entity):
    if entity not in ENTITY_MAP:
        raise Http404
    return ENTITY_MAP[entity]

@login_required
def entity_list(request, entity):
    model, form_class, title = get_entity(entity)
    rows = model.objects.all()[:300]
    return render(request, "dashboard/entity_list.html", {"rows": rows, "entity": entity, "title": title, "can_create": bool(form_class)})

@login_required
def entity_create(request, entity):
    model, form_class, title = get_entity(entity)
    if not form_class:
        messages.warning(request, "هذا القسم يُحدَّث من شاشة الإدارة المتقدمة.")
        return redirect("entity_list", entity=entity)
    form = form_class(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم الحفظ بنجاح.")
        return redirect("entity_list", entity=entity)
    return render(request, "dashboard/entity_form.html", {"form": form, "title": f"إضافة إلى {title}", "entity": entity})

@login_required
def entity_update(request, entity, pk):
    model, form_class, title = get_entity(entity)
    if not form_class:
        raise Http404
    obj = get_object_or_404(model, pk=pk)
    form = form_class(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم تحديث البيانات.")
        return redirect("entity_list", entity=entity)
    return render(request, "dashboard/entity_form.html", {"form": form, "title": f"تعديل {title}", "entity": entity, "object": obj})

@login_required
def entity_delete(request, entity, pk):
    model, _, title = get_entity(entity)
    obj = get_object_or_404(model, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "تم الحذف.")
        return redirect("entity_list", entity=entity)
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": title, "entity": entity})

@login_required
def company_edit(request):
    obj = CompanyProfile.objects.first() or CompanyProfile()
    form = CompanyProfileForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم تحديث بيانات الشركة.")
        return redirect("company_edit")
    return render(request, "dashboard/entity_form.html", {"form": form, "title": "بيانات الشركة", "entity": "company"})

@login_required
def contract_print(request, pk):
    return render(request, "contracts/contract_print.html", {"contract": get_object_or_404(Contract, pk=pk)})

@login_required
def invoice_print(request, pk):
    return render(request, "contracts/invoice_print.html", {"invoice": get_object_or_404(Invoice, pk=pk)})

