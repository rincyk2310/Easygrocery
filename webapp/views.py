from django.shortcuts import render
from adminapp.models import *
from webapp.models import ContactDb, RegisterDb, CartDb, OrderDb


# Create your views here.
def home(request):
    categories=CategoryDb.objects.all()
    latest_products = ProductDb.objects.order_by('-id')[:8]
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    return render(request,'home.html',{
        'categories':categories,
        'latest_products':latest_products,
        'cart_count':cart_count,
    })
def About(request):
    categories=CategoryDb.objects.all()
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    return render(request, 'About.html',{'categories':categories,'cart_count':cart_count})
def All_products(request):
    categories = CategoryDb.objects.all()
    products = ProductDb.objects.all()
    latest_products = ProductDb.objects.order_by('-id')[:3]
    our_products = ProductDb.objects.order_by('-id')[:8]
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    return render(request, 'All_products.html',{'categories':categories,'products':products,'latest_products':latest_products,'our_products':our_products,'cart_count':cart_count})
# def filtered_products(request):
#     return render(request, 'filtered_products.html')

def filtered_products(request,cat_name):
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    products_filtered = ProductDb.objects.filter(category__categoryname=cat_name)
    return render(request, 'filtered_products.html',{'products_filtered':products_filtered,'cart_count':cart_count})

def single_product(request,product_id):
    single_item = ProductDb.objects.get(id=product_id)
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    return render(request,'single_product.html',{'single_item':single_item,'cart_count':cart_count})




# Show the add contact form
# def add_contact(request):
#     return render(request, 'add_contact.html')


# Save the contact from form


# # View all contacts
# def view_contact(request):
#     data = ContactDb.objects.all()
#     return render(request, 'view_contact.html', {'data': data})
#
#
# # Edit a contact
# def edit_contact(request, contact_id):
#     data = ContactDb.objects.get(id=contact_id)
#     return render(request, 'edit_contact.html', {'data': data})
#
#
# # Update contact after edit
# def update_contact(request, contact_id):
#     data = ContactDb.objects.get(id=contact_id)
#
#     if request.method == "POST":
#         data.name = request.POST.get('name')
#         data.email = request.POST.get('email')
#         data.message = request.POST.get('message')
#         data.save()
#         return redirect('view_contact')
#
#
# # Delete a contact
# def delete_contact(request, contact_id):
#     data = ContactDb.objects.get(id=contact_id)
#     data.delete()
#     return redirect('view_contact')

def contact(request):
    categories=CategoryDb.objects.all()
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    return render(request, 'contact.html',{'categories':categories,'cart_count':cart_count})



def save_contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactDb.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('save_contact')

    return render(request, 'contact.html')


def services(request):
        data = ServiceDb.objects.all()
        categories = CategoryDb.objects.all()
        uname = request.session.get('username')
        cart_count = 0
        if uname:
            cart_count = CartDb.objects.filter(username=uname).count()
        return render(request, 'services.html',{'categories':categories,'cart_count':cart_count,'data':data})

def sign_in(request):
    return render(request, 'sign_in.html')


def sign_up(request):
    return render(request, 'sign_up.html')


from django.shortcuts import render, redirect
from .models import RegisterDb

# def sign_up(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         confirm_password = request.POST.get('confirm_password')
#
#         # Password match check
#         if password != confirm_password:
#             # Simply reload the page with a flag for template
#             return render(request, 'sign_up.html', {
#                 'error': "Passwords do not match!",
#                 'username': username,
#                 'email': email,
#             })
#
#         # Save data to database
#         user = RegisterDb(
#             username=username,
#             email=email,
#             password=password,
#             confirm_password=confirm_password
#         )
#         user.save()
#
#         # Redirect or show success directly
#         return render(request, 'sign_up.html', {
#             'success': "Registration successful!"
#         })
#
#     return render(request, 'sign_up.html')



def save_registration(request):
    username=request.POST.get('username')
    email=request.POST.get('email')
    password=request.POST.get('password')
    confirm_password=request.POST.get('confirm_password')
    obj=RegisterDb(username=username,email=email,password=password,confirm_password=confirm_password)
    if RegisterDb.objects.filter(username=username,password=password).exists():
        print("Username already exists..!")
        return redirect('sign_up')
    elif RegisterDb.objects.filter(email=email).exists():
        print("Email already exists..!")
        return redirect('sign_up')
    obj.save()
    return redirect('sign_in')

def user_login(request):
    if request.method == "POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        if RegisterDb.objects.filter(username=username,password=password).exists():
            request.session['username']=username
            request.session['password']=password
            return redirect('home')
        else:
            return redirect('sign_in')
    else:
        return redirect('sign_in')


def user_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect('home')

def cart(request):
    categories= CategoryDb.objects.all()
    uname = request.session.get('username')
    cart_count = 0
    if uname:
        cart_count = CartDb.objects.filter(username=uname).count()
    data=CartDb.objects.filter(username=request.session['username'])
    subtotal = 0
    delivery = 0
    grand_total = 0
    user_data=CartDb.objects.filter(username=request.session['username'])
    for i in user_data:
        subtotal += i.total
        if subtotal > 1000:
            delivery = 0
        elif subtotal > 500:
            delivery = 50
        else:
            delivery = 100
        grand_total = subtotal + delivery

    return render(request,'cart.html',
                  {'data':data,
                   'subtotal':subtotal,
                   'delivery':delivery,
                   'grand_total':grand_total,'categories':categories,'cart_count':cart_count})

def add_to_cart(request):
    if request.method == "POST":
        uname=request.POST.get('username')
        product=request.POST.get('product')
        quantity=request.POST.get('quantity')
        price=request.POST.get('price')
        total=request.POST.get('total')
        pro=ProductDb.objects.filter(productname=product).first()
        img=pro.productimage if pro else None
        obj = CartDb(
            username=uname,
            ProductName=product,
            quantity=quantity,
            price=price,
            total=total,
            product_image=img
        )
        obj.save()
        return redirect(home)



def cart_item_delete(request,item_id):
    data=CartDb.objects.filter(id=item_id)
    data.delete()
    return redirect('cart')

def check_out(request):
    categories = CategoryDb.objects.all()
    uname = request.session.get('username')

    subtotal = 0
    delivery = 0
    grand_total = 0

    if uname:
        cart_items = CartDb.objects.filter(username=uname)

        # Calculate subtotal using loop
        for item in cart_items:
            subtotal += item.total

        # Delivery calculation
        if subtotal > 1000:
            delivery = 0
        elif subtotal > 500:
            delivery = 50
        else:
            delivery = 100

        grand_total = subtotal + delivery
    else:
        cart_items = []

    return render(request, 'check_out.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'delivery': delivery,
        'grand_total': grand_total,
        'categories': categories
    })





def save_order(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        place = request.POST.get('place')
        address = request.POST.get('address')
        mobile = request.POST.get('mobile')

        OrderDb.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            place=place,
            address=address,
            mobile=mobile,
        )

        return redirect('save_order')

    return render(request, 'payment.html')

def payment(request):
    return render(request, 'payment.html')
