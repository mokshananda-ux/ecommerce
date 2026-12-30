from django.shortcuts import get_object_or_404, render
from category.models import Category
from .models import Product

def store(request, category_slug=None):
    if category_slug is not None:
        categories = get_object_or_404(
            Category,
            slug=category_slug,
            is_active=True,
        )
        category_ids = []
        if categories.parent_id is None:
            category_ids.extend(
                categories.children.filter(is_active=True).values_list("pk", flat=True)
            )
        else:
            category_ids.append(categories.pk)
        products = Product.objects.filter(
            category_id__in=category_ids,
            is_available=True,
        )
    else:
        categories = None
        products = Product.objects.filter(is_available=True)

    context = {
        'products': products,
        'product_count': products.count(),
        'categories': categories,
    }

    return render(request, 'store/store.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    context = {
        'product': product,
    }
    return render(request, 'store/product_detail.html', context)
