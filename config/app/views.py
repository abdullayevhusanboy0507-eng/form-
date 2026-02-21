from unicodedata import category
from django.http import HttpRequest
from django.shortcuts import render, redirect

from .forms import ServiceForm, ServiceCategoryForm, MechanicForm
from .models import Service, ServiceCategory, Mechanic

def home(request):
    service_categories = ServiceCategory.objects.all()
    services = Service.objects.all()
    mechanics = Mechanic.objects.all()

    context = {
        "service_categories": service_categories,
        "services": services,
        "mechanics": mechanics
    }

    return render(request, "app/index.html", context)


def service_by_category(request, category_id):
    service_category = ServiceCategory.objects.get(pk=category_id)
    services = Service.objects.filter(category_id=category_id).select_related("mechanic")

    context = {
        "service_category": service_category,
        "services": services,
    }

    return render(request, "app/service_category.html", context)

def mechanic_detail(request, pk):
    mechanic = Mechanic.objects.get(pk=pk)

    context = {
        "mechanic": mechanic
    }
    
    return render(request, "app/mechanic_detail.html", context)


def service_detail(request, pk):
    service = Service.objects.get(pk=pk)

    context = {
        "service": service
    }

    return render(request, "app/detail.html", context)


def create_service(request: HttpRequest):
    if request.method == 'POST':
        form = ServiceForm(request.POST, files=request.FILES)
        if form.is_valid():
            service = form.save()
            return redirect("service_detail", pk=service.pk)
    else:
        form = ServiceForm()
        
    context = {
        "form": form
    }

    return render(request, "app/create_service.html", context)


def create_category(request: HttpRequest):
    if request.method == 'POST':
        form = ServiceCategoryForm(request.POST)
        if form.is_valid():
            category = form.save()  
            return redirect("service_by_category", category_id=category.pk)
    
    else:
        form = ServiceCategoryForm()
        
    context = {
        "form": form
    }

    return render(request, "app/create_category.html", context)


def create_mechanic(request: HttpRequest):
    if request.method == 'POST':
        form = MechanicForm(request.POST, request.FILES)
        if form.is_valid():
            mechanic = form.save()
            return redirect("mechanic_detail", pk=mechanic.pk)
    else:
        form = MechanicForm()

    context = {
        "form": form
    }
    
    return render(request, "app/create_mechanic.html", context)


