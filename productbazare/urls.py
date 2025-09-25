from django.urls import path
from . import views
from .views import *
 
 
 
 

urlpatterns = [
    
    path('',views.home,name='home'),
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('sel/man/',views.selsman,name='selsman'),
    path('buyer/pro/',views.buyers,name='buyers'),
    path('product/',views.product,name='product'),
    path('list/popoler/product/',views.list_popoler_product,name='list_popoler_product'),
    path('product/entry/',views.product_entry,name='product_entry'),
 
]