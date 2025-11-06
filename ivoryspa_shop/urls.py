from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products.views import store  # Página principal pública
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Panel de administración
    path('admin/', admin.site.urls),

    # Página principal (tienda visible para los usuarios)
    path('', store, name='store'),

    # Rutas de productos (CRUD y demás)
    path('products/', include('products.urls')),

    # Rutas de autenticación (login, registro, etc.)
    path('accounts/', include('accounts.urls')),

    # Logout (para el botón en base.html)
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]

# Mostrar archivos multimedia (imágenes, etc.) en modo desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
