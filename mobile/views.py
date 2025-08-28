from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.template import loader
from .models import Category,Products
from django.shortcuts import get_object_or_404
# Create your views here.

def Welcome(request):
    return HttpResponse('أهلاً بكم في دروس جانقو')

def product_list(request):
    products = Products.objects.all()
    return render(request, 'product_list.html', {'products': products})

def Landpage(request):
    category=Category.objects.all() # قراءة البيانات من الجدول category 
    
    context={
        'data':category
    }
    return render(request,'landpage.html',context )


def Aboutus(request):
    template=loader.get_template('aboutus.html')
    return HttpResponse(template.render())

def blog(request):
    template=loader.get_template('blog.html')
    return HttpResponse(template.render())

def Getdata(request):
    data={
        'name':'احمد',
        'age':25,
        'skills':['python','Django','HTML']
    }
    return JsonResponse(data)

def datasend(request,name):
    return HttpResponse(name)

def Add(request,d1,d2):
    return HttpResponse(d1+d2)

def example(request,p1,p2,p12):
    return HttpResponse (p1 + " " + p2 + " " + p12)

def invoice(request):
    phone_id = None
    full_name = ""
    phone = ""
    email = ""

    phone_id = request.POST.get("phone_id") or request.GET.get("phone_id")
    full_name = request.POST.get("full_name")
    phone = request.POST.get("phone")
    email = request.POST.get("email")

    phone_data = [
        {
            "id": "0001",
            "name": "iphone 15 pro",
            "brand": "Apple",
            "price": 4599,
            "storage": "255GB",
            "color": "White",
            "image": "images/iphone15.jpg"
        },
        {
            "id": "0002",
            "name": "Galaxy s24 Ultra",
            "brand": "Samsung",
            "price": 3999,
            "storage": "255GB",
            "color": "Gray",
            "image": "images/galaxy_s24.jpg"
        },
        {
            "id": "0003",
            "name": "Pixel 8 pro",
            "brand": "Google",
            "price": 3299,
            "storage": "255GB",
            "color": "Gray",
            "image": "images/pixel8.jpg"
        },
        {
            "id": "0004",
            "name": "Pixel 8 pro",
            "brand": "Google",
            "price": 3299,
            "storage": "255GB",
            "color": "Gray",
            "image": "images/pixel8.jpg"
        },
    ]

    phones = [p for p in phone_data if str(p["id"]) == str(phone_id)] if phone_id else []

    return render(request, "invoice.html", {
        "full_name": full_name,
        "phone": phone,
        "email": email,
        "product": phones
    })

def runindex(request):
    template=loader.get_template('index.html')
    return HttpResponse(template.render())


def GetphoneMenue(request):
    id = request.GET.get("id")

    if not id or not id.isdigit():
        return HttpResponse("معرّف التصنيف غير صالح.", status=400)

    category = get_object_or_404(Category, id=id)
    products = Products.objects.filter(category_id=id)

    context = {
        "category": category,
        "products": products
    }

    return render(request, "phonemenue.html", context)

def details(request, id):
    product = get_object_or_404(Products, id=id)
    return render(request, "details.html", {"product": product})
