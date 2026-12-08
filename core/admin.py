from django.contrib import admin
from .models import CompanyProfile, Service, Client, Lead, Project, ContractTemplate, Contract, Invoice, Payment, Expense, Task

admin.site.register(CompanyProfile)
admin.site.register(Service)
admin.site.register(ContractTemplate)

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "client_type", "status", "created_at")
    search_fields = ("name", "phone", "email")
    list_filter = ("status", "client_type")

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "service", "status", "created_at")
    list_filter = ("status", "service")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "client", "status", "progress", "due_date")
    list_filter = ("status", "priority", "service")
    search_fields = ("code", "title", "client__name")

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ("number", "client", "title", "total_amount", "status", "start_date")
    list_filter = ("status", "client_signed", "company_signed")
    search_fields = ("number", "title", "client__name")

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("number", "client", "issue_date", "subtotal", "status")
    list_filter = ("status", "issue_date")

admin.site.register(Payment)
admin.site.register(Expense)
admin.site.register(Task)

