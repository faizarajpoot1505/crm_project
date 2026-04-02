from django.urls import path
from .views import dashboard
from . import views

urlpatterns = [
    
    path('dashboard/', dashboard, name='dashboard'),
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_lead, name='add_lead'),
    path('', views.home, name='home'),
    
]

