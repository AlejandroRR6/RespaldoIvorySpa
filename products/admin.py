from django.contrib import admin
from .models import Product  # ✅ Importa el modelo real, no lo redefinas

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "stock", "created_at")
    search_fields = ("name", "description")
    list_filter = ("created_at",)
