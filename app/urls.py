from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    # Kurslar
    path('courses/', views.course_list, name='course_list'),
    path('courses/<slug:slug>/', views.course_detail, name='course_detail'),

    # Filiallar
    path('branches/', views.branch_list, name='branch_list'),
    path('branches/<slug:slug>/', views.branch_detail, name='branch_detail'),

    # Ro'yxatdan o'tish
    path('registration/', views.registration, name='registration'),
    path('registration/success/', views.registration_success, name='registration_success'),

    # Boshqa
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]