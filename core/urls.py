from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("about/", views.about, name="about"),
    path("contact/", views.quote_request, name="quote_request"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/company/", views.company_edit, name="company_edit"),
    path("dashboard/<str:entity>/", views.entity_list, name="entity_list"),
    path("dashboard/<str:entity>/new/", views.entity_create, name="entity_create"),
    path("dashboard/<str:entity>/<int:pk>/edit/", views.entity_update, name="entity_update"),
    path("dashboard/<str:entity>/<int:pk>/delete/", views.entity_delete, name="entity_delete"),
    path("dashboard/contracts/<int:pk>/print/", views.contract_print, name="contract_print"),
    path("dashboard/invoices/<int:pk>/print/", views.invoice_print, name="invoice_print"),
]

