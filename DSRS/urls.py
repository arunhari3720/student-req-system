from django.contrib import admin
from django.urls import path, include

from student import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', include('student.urls')),

    path('', views.index_view, name='index'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contactus/', views.ContactUsView.as_view(), name='contactus'),
    path('depts/', views.DeptsView.as_view(), name='depts'),
    path('logout/', views.user_logout, name='logout'),
    path('home/', views.home, name='home'),
]