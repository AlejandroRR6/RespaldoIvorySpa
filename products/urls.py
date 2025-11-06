from django.urls import path
from . import views
from .views import (
    ProductListView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
)

urlpatterns = [
    # 🔹 CRUD (solo visible para el admin)
    path("manage/", ProductListView.as_view(), name="manage"),
    path("create/", ProductCreateView.as_view(), name="create"),
    path("<int:pk>/update/", ProductUpdateView.as_view(), name="update"),
    path("<int:pk>/delete/", ProductDeleteView.as_view(), name="delete"),

    # 🔹 Tienda pública (vista para los usuarios)
    path("store/", views.store, name="store"),

    # 🔹 Carrito de compras
    path("cart/", views.cart_view, name="cart"),  # <-- este nombre se usa en base.html
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
]
