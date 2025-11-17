from django.urls import path 
from pagess import views

urlpatterns = [
    path("",views.home,name='home'),
]


