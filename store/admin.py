from django.contrib import admin
from .models import Product

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_available', 'category', 'created_at', 'updated_at')
    prepopulated_fields = {'slug': ('name',)}

admin.site.register(Product, ProductAdmin)

