from django.urls import path
from user import views

urlpatterns =[
    path('register/',views.register,name='register'),
    path('user_register/',views.user_reg,name='user_register'),
    path('login/',views.uslogin,name='uslogin'),
    path('index/',views.index,name='index'),
    path('userHome/',views.userHome,name='userHome'),
]

