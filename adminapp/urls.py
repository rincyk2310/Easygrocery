from django.urls import path
from adminapp import views
urlpatterns=[
    path('dashboard/',views.dashboard,name='dashboard'),

    path('add_product/', views.add_product, name='add_product'),
    path('view_product/', views.view_product, name='view_product'),
    path('save_product/', views.save_product, name='save_product'),
    path('edit_product/<int:pdt_id>/', views.edit_product, name='edit_product'),
    path('delete_product/<int:pdt_id>/', views.delete_product, name='delete_product'),
    path('update_product/<int:pdt_id>/', views.update_product, name='update_product'),

    path('add_category/', views.add_category, name='add_category'),
    path('save_category/', views.save_category, name='save_category'),
    path('view_category/', views.view_category, name='view_category'),
    path('edit_category/<int:cat_id>/', views.edit_category, name='edit_category'),
    path('delete_category/<int:cat_id>/', views.delete_category, name='delete_category'),
    path('update_category/<int:cat_id>/', views.update_category, name='update_category'),

    path('add_service/', views.add_service, name='add_service'),
    path('view_service/', views.view_service, name='view_service'),
    path('save_service/', views.save_service, name='save_service'),
    path('edit_service/<int:s_id>/', views.edit_service, name='edit_service'),
    path('delete_service/<int:s_id>/', views.delete_service, name='delete_service'),
    path('update_service/<int:s_id>/', views.update_service, name='update_service'),


    path('admin_loginpage/', views.admin_loginpage, name='admin_loginpage'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),

    path('contact_data/', views.contact_data, name='contact_data'),
]