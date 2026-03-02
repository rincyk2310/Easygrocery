from django.shortcuts import render,redirect
from adminapp.models import *
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.shortcuts import get_object_or_404, redirect
from .models import ProductDb, CategoryDb,ServiceDb
from webapp.models import ContactDb
from django.contrib import messages

# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')

def add_product(request):
    categories = CategoryDb.objects.all()
    return render(request, 'add_product.html', {'categories': categories})

def view_product(request):
        data = ProductDb.objects.all()
        return render(request, 'view_product.html', {'data': data})

def save_product(request):
    if request.method == "POST":
        category_id = request.POST.get('category')
        category = get_object_or_404(CategoryDb, id=category_id)  # get instance
        productname = request.POST['productname']
        price = request.POST['price']
        Description = request.POST['Description']
        productimage = request.FILES.get('productimage')

        ProductDb.objects.create(
            category=category,  # assign the instance, not the ID
            productname=productname,
            price=price,
            Description=Description,
            productimage=productimage
        )
        messages.success(request, "Product added successfully...!")
        return redirect('add_product')


def update_product(request, pdt_id):
    product = get_object_or_404(ProductDb, id=pdt_id)
    categories = CategoryDb.objects.all()

    if request.method == "POST":
        category_id = request.POST.get('category')
        # Only assign if a valid integer ID was submitted
        if category_id and category_id.isdigit():
            product.category = get_object_or_404(CategoryDb, id=int(category_id))

        product.productname = request.POST.get('productname')
        product.price = request.POST.get('price')
        product.Description = request.POST.get('Description')

        if 'productimage' in request.FILES:
            product.productimage = request.FILES['productimage']

        product.save()
        return redirect('view_product')
        messages.success(request, "Product updated successfully...!")

    return render(request, 'edit.html', {'product': product, 'categories': categories})



def delete_product(request,pdt_id):
    data=ProductDb.objects.filter(id=pdt_id)
    data.delete()
    messages.error(request, "product deleted successfully...!")
    return redirect('view_product')


def edit_product(request, pdt_id):
    product = ProductDb.objects.get(id=pdt_id)
    categories = CategoryDb.objects.all()
    return render(request, 'edit_product.html', {'product': product, 'categories': categories})


def add_category(request):
    return render(request, 'add_category.html')

def save_category(request):
    if request.method == "POST":
        categoryname = request.POST.get('categoryname')
        Description = request.POST.get('Description')
        categoryimage=request.FILES['categoryimage']
        CategoryDb.objects.create(categoryname=categoryname,Description=Description,categoryimage=categoryimage)
        messages.success(request,"Category added successfully...!")
        return redirect('add_category')

def update_category(request, cat_id):
    data = CategoryDb.objects.get(id=cat_id)

    if request.method == "POST":
        data.categoryname = request.POST.get('categoryname')
        data.Description = request.POST.get('Description')

        if 'categoryimage' in request.FILES:
            data.categoryimage = request.FILES['categoryimage']

        data.save()
        messages.success(request, "Category updateded successfully...!")
        return redirect('edit_category')

def delete_category(request,cat_id):
    data=CategoryDb.objects.filter(id=cat_id)
    data.delete()
    messages.error(request, "category added successfully...!")
    return redirect('view_category')

def edit_category(request,cat_id):
    data=CategoryDb.objects.get(id=cat_id)
    return render(request,'edit_category.html',{'data':data})


def view_category(request):
    data = CategoryDb.objects.all()
    return render(request, 'view_category.html', {'data': data})






def add_service(request):
    messages.success(request, "Services added successfully...!")
    return render(request, 'add_service.html')

def save_service(request):
    if request.method == "POST":
        servicename = request.POST.get('servicename')
        Description = request.POST.get('Description')
        serviceimage=request.FILES['serviceimage']
        ServiceDb.objects.create(servicename=servicename,Description=Description,serviceimage=serviceimage)
        return redirect('add_service')

def update_service(request, s_id):
    data = ServiceDb.objects.get(id=s_id)

    if request.method == "POST":
        data.servicename = request.POST.get('servicename')
        data.Description = request.POST.get('Description')

        if 'serviceimage' in request.FILES:
            data.serviceimage = request.FILES['serviceimage']

        data.save()
        return redirect('view_service')

def delete_service(request,s_id):
    data=ServiceDb.objects.filter(id=s_id)
    data.delete()
    return redirect('view_service')

def edit_service(request,s_id):
    data=ServiceDb.objects.get(id=s_id)
    return render(request,'edit_service.html',{'data':data})


def view_service(request):
    data = ServiceDb.objects.all()
    return render(request, 'view_service.html', {'data': data})





def admin_loginpage(request):
    return render(request,'admin_loginpage.html')
def admin_login(request):
    if request.method == "POST" :
        username=request.POST.get('username')
        password=request.POST.get('password')

        if User.objects.filter(username__contains =username).exists():
            user = authenticate(username=username,password=password)
            if user is not None:
                login(request,user)
                request.session['username'] = username
                request.session['password'] = password
                return redirect(dashboard)
            else:
                print("Invalid Password ")
                return redirect(admin_loginpage)
        else:
            print("User not found")
            return redirect(admin_loginpage)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_loginpage)

def contact_data(request):
    data=ContactDb.objects.all()
    return render(request, 'contact_data.html', {'data': data})

