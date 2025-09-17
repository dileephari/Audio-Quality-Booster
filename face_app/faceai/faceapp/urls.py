from django.urls import path
from . import views
from .views import logout_view




urlpatterns = [
    path('', views.home, name='home'),   
    path('upload/', views.upload_audio, name='upload'),  
    path('result/<int:pk>/', views.result, name='result'),
    path('register/', views.register,name='register'),
    path('login', views.login_user, name='login'),
    path('logout/', logout_view, name='logout'),
]