from django.db import models
from django.utils import timezone
from category.models import Category


class Product(models.Model):
    sku = models.CharField(max_length=40, unique=True)
    name = models.CharField(max_length=120, db_index=True)
    slug = models.SlugField(max_length=140, unique=False, db_index=True) 
    description = models.TextField(blank=True)
    brand = models.CharField(max_length=80, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    images = models.ImageField(upload_to='photos/products', blank=True)
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name='products'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name




class ProductItem(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Borrador'
        AVAILABLE = 'available', 'Disponible'
        RESERVED = 'reserved', 'Reservado'
        SOLD = 'sold', 'Vendido'
        ARCHIVED = 'archived', 'Archivado'

    product = models.ForeignKey(
        Product, on_delete=models.PROTECT, related_name='items'
    )
    
    size = models.CharField(max_length=30, blank=True)
    condition_notes = models.CharField(max_length=200, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    compare_at_price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.DRAFT
    )
    reserved_until = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'product']),
            models.Index(fields=['status', 'reserved_until']),
        ]