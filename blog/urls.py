from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name= 'index'),
    path('fullblog/<int:pk>/', views.fullblog, name='fullblog'),
    path('signup', views.signup, name= 'signup'),
    path('login', views.user_login, name='login' ),
    path('logout', views.user_logout, name= 'logout'),
    path('create/', views.create_blog, name='create_blog')
    
]