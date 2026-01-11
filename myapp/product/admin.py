from django.contrib import admin

from myapp.product.models import Category, Product, ProductImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description', 'created_at', 'updated_at']
    search_fields = ['name', 'created_at', 'updated_at']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'quantity', 'category', 'description', 'created_at', 'updated_at']
    search_fields = ['name', 'price', 'quantity', 'category', 'created_at', 'updated_at']

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'image_key', 'order', 'created_at', 'updated_at']
    search_fields = ['product', 'image_key', 'order', 'created_at', 'updated_at']