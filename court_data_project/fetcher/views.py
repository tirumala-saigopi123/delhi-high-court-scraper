from .models import CaseDetail
from django.shortcuts import render
from .scraper import fetch_case_details  # Import scraper function

def index(request):
    context = {}

    if request.method == "POST":
        ct = request.POST.get("case_type")
        cn = request.POST.get("case_number")
        fy = request.POST.get("filing_year")

        try:
            result = fetch_case_details(ct, cn, fy)
            CaseDetail.objects.create(
                case_type=ct,
                case_number=cn,
                filing_year=fy,
                parties=result.get("parties", ""),
                filing=result.get("filing", ""),
                hearing=result.get("hearing", ""),
                pdf=result.get("pdf", "")
            )

            context["result"] = result
        except Exception as e:
            context["error"] = str(e)

    return render(request, "fetcher/index.html", context)