from django.db.models import Exists, OuterRef, Prefetch

from category.models import Category
from store.models import Product


def _has_available_products():
    return Exists(
        Product.objects.filter(
            category=OuterRef("pk"),
            is_available=True,
        )
    )


def menu_links(request):
    active_subcategories_with_products = Category.objects.filter(
        parent=OuterRef("pk"),
        is_active=True,
    ).annotate(
        has_available_products=_has_available_products(),
    ).filter(
        has_available_products=True,
    )

    subcategories_with_products = Category.objects.filter(
        is_active=True,
    ).annotate(
        has_available_products=_has_available_products(),
    ).filter(
        has_available_products=True,
    )

    links = Category.objects.filter(
        parent__isnull=True,
        is_active=True,
    ).annotate(
        has_available_subcategories=Exists(active_subcategories_with_products),
    ).filter(
        has_available_subcategories=True,
    ).filter(
        ~Exists(Product.objects.filter(category=OuterRef("pk"))),
    ).prefetch_related(
        Prefetch(
            "children",
            queryset=subcategories_with_products,
            to_attr="menu_subcategories",
        )
    )

    return dict(links=links)