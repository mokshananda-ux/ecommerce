from django.urls import path
from . import views

urlpatterns = [
    path('', views.store, name='store'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('<slug:category_slug>/', views.store, name='store_products_by_category'),
]