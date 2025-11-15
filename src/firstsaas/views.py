import pathlib
from django.http import HttpResponse
from django.shortcuts import render


from visits.models import PageVisit

this_dir = pathlib.Path(__file__).resolve().parent


def home_page_view(request, *args, **kwargs):
    path = request.path
    qs = PageVisit.objects.all()
    page_qs = PageVisit.objects.filter(path=path)
    my_title = "My Page updated"
    my_context = {
        "title": my_title,
        "second": "testing",
        "queryset": qs,
        "page_visit_count": page_qs.count(),
        "total_visit_count": qs.count(),
        "percent": page_qs.count() / qs.count() * 100 if qs.count() > 0 else 0,
    }
    # path = request.path
    # print("PATH:", path)
    html_template = "home.html"
    PageVisit.objects.create(path=path)
    return render(request, html_template, my_context)


