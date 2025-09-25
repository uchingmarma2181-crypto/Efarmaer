from django.shortcuts import render
from .models import*


# Create your views here.
 
def home(request):
     
    return render(request, "products/products.html")


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        address = request.POST.get('address')
        profile_pic = request.FILES.get('profile_pic')  # If it's a file upload
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')


        data_stor = Registeracount.objects.create(
            name=name,
            contact=contact,
            address=address,
            profile_pic=profile_pic,
        )
        data_stor.save()

        

    return render(request, "usertype/logsingdata/registerform.html")




def login(request):
     
    return render(request, "usertype/logsingdata/acount_login.html")



def selsman(request):
     
    return render(request, "usertype/selsfarmar/main_user_profile.html")


def buyers(request):
     
    return render(request, "usertype/buyer/buyer.html")


def product(request):
     
    return render(request, "products/products.html")


def list_popoler_product(request):
     
     return render(request,"products/listpopulerpro.html")
 

def product_entry(request):
     
     return render(request,"usertype/logsingdata/entry_product.html")


