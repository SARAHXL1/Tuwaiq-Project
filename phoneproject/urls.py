"""
URL configuration for phoneproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mobile import views
from django.conf import settings
from django.conf.urls.static import static
from mobile.views import GetphoneMenue

urlpatterns = [
    path('', views.Landpage, name='landpage'),
    path('details/<int:id>/', views.details, name='details'),
    path('admin/', admin.site.urls),
    path('welcome/',views.Welcome),
    path('getdata/d/',views.Getdata),
    path('cart/', views.cart, name='cart'),
    path('senddata/<str:name>/',views.datasend),
    path('add/<int:d1>/<int:d2>',views.Add),
    path('example/<str:p1>/<str:p2>/<str:p12>/',views.example),
    path('runindex/',views.runindex),
    path('aboutus/',views.Aboutus,name='aboutus'),
    path('blog/',views.blog,name='blog'),
    path('getphone/',views.GetphoneMenue,name='getphone'),
    path('products/', views.product_list, name='product_list'),
    path('your-path/', GetphoneMenue, name='phonemenue'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('buy-now/<int:id>/', views.buy_now, name='buy_now'),
    path('increase/<int:product_id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:product_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('order/confirmation/', views.order_confirmation, name='order_confirmation'),
    path('GetphoneMenue/', views.GetphoneMenue, name='getphone')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
