from django.shortcuts import render
from .models import VisitCount
from django.db import transaction

def home_view(request):
    with transaction.atomic():
        visit_count, created = VisitCount.objects.get_or_create(pk=1)
        
        visit_count.count += 1
        visit_count.save()

    context = {
        'visit_count': visit_count.count  
    }
    return render(request, 'licznik/home.html', context)