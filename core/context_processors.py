from .models import CompanyProfile

def company_profile(request):
    try:
        company = CompanyProfile.objects.first()
    except Exception:
        company = None
    return {"company": company}

