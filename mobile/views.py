from django.shortcuts import render , redirect
from django.http import HttpResponse,JsonResponse
from django.template import loader
from .models import Category,Products
from django.shortcuts import get_object_or_404
import random
# Create your views here.
from .models import Category, Products
Product = Products
def Welcome(request):
    return HttpResponse('أهلاً بكم في دروس جانقو')

def product_list(request):
    products = Products.objects.all()
    return render(request, 'product_list.html', {'products': products})

def Landpage(request):
    category = Category.objects.all()
    cart_count = len(request.session.get('cart', []))
    context = {
        'data': category,
        'cart_count': cart_count
    }
    return render(request, 'landpage.html', context)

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

from .models import Products  # تأكد أن هذا موجود في الأعلى

def cart(request):
    cart_dict = request.session.get('cart', {})
    if isinstance(cart_dict, list):
        from collections import Counter
        cart_dict = Counter(cart_dict)

    products = Products.objects.filter(id__in=cart_dict.keys())
    total_price = sum(product.price * cart_dict[str(product.id)] for product in products)

    for product in products:
        product.quantity = cart_dict.get(str(product.id), 0)

    return render(request, "cart.html", {
        "product": products,
        "total_price": total_price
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

def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart = request.session.get('cart', {})

    # تأكد أن cart عبارة عن dict (بناءً على structure موحّد)
    if isinstance(cart, list):
        # حوّل القائمة إلى dict بعدد الكميات
        from collections import Counter
        cart = dict(Counter(cart))

    product_id = str(id)
    cart[product_id] = cart.get(product_id, 0) + 1
    request.session['cart'] = cart

    # التحقق من إعادة التوجيه
    redirect_to = request.GET.get('redirect')
    if redirect_to == 'cart':
        return redirect('cart')
    return redirect(request.META.get('HTTP_REFERER', '/'))

def buy_now(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        cart = request.session.get('cart', {})

        if isinstance(cart, list):
            new_cart = {}
            for pid in cart:
                new_cart[pid] = new_cart.get(pid, 0) + 1
            cart = new_cart

        cart[str(product_id)] = cart.get(str(product_id), 0) + 1
        request.session['cart'] = cart
        return redirect('cart')


def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})

    # تحويل list إلى dict إذا احتجنا
    if isinstance(cart, list):
        from collections import Counter
        cart = Counter(cart)

    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})

    # تحويل list إلى dict إذا احتجنا
    if isinstance(cart, list):
        from collections import Counter
        cart = Counter(cart)

    if str(product_id) in cart:
        if cart[str(product_id)] > 1: 
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]

    request.session['cart'] = cart
    return redirect('cart')

def order_confirmation(request):
    order_number = random.randint(100000, 999999)
    return render(request, 'order_confirmation.html', {'order_number': order_number})

def order_confirmation(request):
    order_number = random.randint(100000, 999999)
    return render(request, 'order_confirmation.html', {'order_number': order_number})
