from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('internships/', views.internship_list_view, name='internship_list'),
    path('internships/create/', views.create_internship_view, name='create_internship'),
    path('internships/<int:internship_id>/apply/', views.apply_view, name='apply'),
    path('applications/', views.application_list_view, name='application_list'),
    path('companies/register/', views.company_registration_view, name='company_registration'),
]