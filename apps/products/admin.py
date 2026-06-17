from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'name', 'price', 'stock_quantity', 'created_at', 'updated_at')
    search_fields = ('code', 'name', 'description')
    list_filter = ('created_at', 'updated_at')
    ordering = ('-created_at',)
