from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('colleges/', views.colleges, name='colleges'),
    path('students/', views.students, name='students'),
    path('address/', views.address, name='address'),
    path('email/', views.email, name='email'),
    path('register/', views.register, name='register'),
      path('login/', views.user_login, name="login"),
]