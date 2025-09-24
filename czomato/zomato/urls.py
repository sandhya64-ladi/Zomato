from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('add/',views.add_product,name='product'),
    path('product/',views.product_details,name='product_list'),
    path('add2/',views.add_order,name='order'),
    path('order/',views.order_details,name='order_list'),
    path('customer/',views.customer_details,name='customer'),
    path('main/',views.main,name='main'),
    path('search/',views.search,name='search'),
    path('result/',views.getid,name='result')
]
