from django.urls import path
from django.shortcuts import redirect
from django.contrib.auth.views import LogoutView
from .views import RegisterView, CustomLoginView, home_view, gestionar_usuarios
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', lambda request: redirect('register/')), 
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('home/', home_view, name='home'),
    path('gestionar-usuarios/', gestionar_usuarios, name='gestionar_usuarios'),
]

urlpatterns = [
    path('', views.lista_productos, name='lista_productos'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('eliminar/<int:producto_id>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
]



urlpatterns = [
    
    path('register/', views.RegisterView.as_view(), name='register'),

    
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),

    
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    
    path('home/', views.home_view, name='home'),

   
    path('gestionar/', views.gestionar_usuarios, name='gestionar_usuarios'),
]
