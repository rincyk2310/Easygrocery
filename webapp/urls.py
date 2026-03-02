from django.urls import path
from webapp import views
from webapp.views import user_login

urlpatterns = [
    path('home/', views.home, name='home'),
    path('About/', views.About, name='About'),
    path('All_products/',views.All_products, name='All_products'),
    path('filtered_products/<cat_name>/',views.filtered_products,name='filtered_products'),
    path('single_product/<int:product_id>/',views.single_product,name='single_product'),

    path('contact/',views.contact,name='contact'),
    path('save-contact/', views.save_contact, name='save_contact'),


    path('sign_in/',views.sign_in,name='sign_in'),
    path('sign_up/',views.sign_up,name='sign_up'),
    path('user_logout/',views.user_logout,name='user_logout'),


    path('save_registration/',views.save_registration,name='save_registration'),
    path('user_login/',views.user_login,name='user_login'),

    path('services/', views.services, name='services'),


    path('cart/',views.cart,name='cart'),
    path('add_to_cart/',views.add_to_cart,name='add_to_cart'),
    path('cart_item_delete/<int:item_id>/', views.cart_item_delete, name='cart_item_delete'),

    path('check_out/', views.check_out, name='check_out'),
    path('save_order/', views.save_order, name='save_order'),

    path('payment/',views.payment,name='payment'),
]
