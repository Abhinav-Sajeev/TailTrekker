from django.urls import path
from vendor import views

urlpatterns = [
    path('register/',views.vendor_register,name='vendor_register'),
    path('login/',views.vendor_login,name='vendor_login'),
    path('vendorHome/',views.vendrHome,name='vendrHome'),
]
