"""
URL configuration for Employee_Management_System project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('registration/',views.registration,name='registration'),
    path('login/', views.adminlogin, name='login'),
    path('dashboard/', views.admindashboard, name='dashboard'),
    path('addemployee/', views.addemployee, name='addemployee'),
    path('viewemployee/', views.viewemployee, name='viewemployee'), 
    path('updateemployee/<int:id>/', views.updateemployee, name='updateemployee'),
    path('deleteemployee/<int:id>/', views.deleteemployee, name='deleteemployee'),
    path('searchemployee/', views.searchemployee, name='searchemployee'),
    path('', views.loginpage, name='loginpage'),
    path('userlogin/', views.userlogin, name='userlogin'), 
    path('userdashboard/', views.userdashboard, name='userdashboard'),
    path('logout/', views.logoutuser, name='logoutuser'),
    path('blockemployee/<int:id>/',views.blockemployee,name='blockemployee'),

    path('unblockemployee/<int:id>/',views.unblockemployee,name='unblockemployee')
]
