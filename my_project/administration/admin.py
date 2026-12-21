from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'price', 'date_added')
    search_fields = ('title', 'brand', 'description')
    list_filter = ('date_added',)
