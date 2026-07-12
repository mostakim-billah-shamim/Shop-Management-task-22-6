from django.urls import path
from .views import *

urlpatterns = [
    path('', dashboardpage, name='dashboard'),


    path('registration/', RegPage, name='registration'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),

    path('addCategory/', categoryPage, name='addCategory'),
    path('addProduct/', ProductPage, name='addProduct'),
    path('editProduct/<str:id>/', EditProductPage, name='editProduct'),
    path('delProduct/<str:id>/', DeleteProductPage, name='deleteProduct'),



    path('viewProduct/<str:id>/', viewProduct, name='viewProduct'),
    path('orderlist/', OrderListPage, name='orderlist'),
    path('p_status/<str:id>/', p_statusPage, name='p_status'),
    path('c_status/<str:id>/', c_statusPage, name='c_status'),
    path('ca_status/<str:id>/', ca_statusPage, name='ca_status'),
    path('DeleteOrder/<str:id>/', DeleteOrderPage, name='DeleteOrder'),
]