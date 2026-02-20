
from django.urls import path
from . import views
from branches import views
app_name = "branches"

urlpatterns = [
    path('', views.home, name='home'),
    path('<str:college>/', views.branch, name='branch'),
    path("index/",views.index,name='index'),
]
