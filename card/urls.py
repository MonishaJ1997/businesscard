
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),          # use views.home
    path('profile/', views.profile, name='profile'),
]
