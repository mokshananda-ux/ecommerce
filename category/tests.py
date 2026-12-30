from django.test import TestCase

from category.context_processors import menu_links
from category.models import Category
from store.models import Product


class MenuLinksTests(TestCase):
    def test_root_categories_with_direct_products_are_excluded(self):
        root_categories = [
            Category.objects.create(name=name, slug=slug)
            for name, slug in (
                ("ACCESORIOS", "accesorios"),
                ("CALZADO", "calzado"),
                ("Tenis", "tenis"),
            )
        ]
        for index, category in enumerate(root_categories):
            Product.objects.create(
                sku=f"SKU-ROOT-{index}",
                name=f"Available product {index}",
                slug=f"available-root-product-{index}",
                price="10.00",
                category=category,
                is_available=True,
            )

        links = list(menu_links(None)["links"])

        self.assertEqual(links, [])

    def test_only_active_parents_with_active_subcategories_and_available_products(self):
        visible_parent = Category.objects.create(name="Visible", slug="visible")
        visible_child = Category.objects.create(
            name="Visible child",
            slug="visible-child",
            parent=visible_parent,
        )
        Product.objects.create(
            sku="SKU-VISIBLE",
            name="Available product",
            slug="available-product",
            price="10.00",
            category=visible_child,
            is_available=True,
        )

        unavailable_parent = Category.objects.create(name="Unavailable", slug="unavailable")
        unavailable_child = Category.objects.create(
            name="Unavailable child",
            slug="unavailable-child",
            parent=unavailable_parent,
        )
        Product.objects.create(
            sku="SKU-UNAVAILABLE",
            name="Unavailable product",
            slug="unavailable-product",
            price="10.00",
            category=unavailable_child,
            is_available=False,
        )

        inactive_parent = Category.objects.create(
            name="Inactive parent",
            slug="inactive-parent",
            is_active=False,
        )
        inactive_child = Category.objects.create(
            name="Inactive child",
            slug="inactive-child",
            parent=inactive_parent,
        )
        Product.objects.create(
            sku="SKU-INACTIVE",
            name="Product under inactive parent",
            slug="inactive-product",
            price="10.00",
            category=inactive_child,
            is_available=True,
        )

        inactive_subcategory_parent = Category.objects.create(
            name="Inactive subcategory parent",
            slug="inactive-subcategory-parent",
        )
        inactive_subcategory = Category.objects.create(
            name="Inactive subcategory",
            slug="inactive-subcategory",
            parent=inactive_subcategory_parent,
            is_active=False,
        )
        Product.objects.create(
            sku="SKU-INACTIVE-SUBCATEGORY",
            name="Product under inactive subcategory",
            slug="inactive-subcategory-product",
            price="10.00",
            category=inactive_subcategory,
            is_available=True,
        )

        links = list(menu_links(None)["links"])

        self.assertEqual([category.pk for category in links], [visible_parent.pk])
        self.assertEqual(
            [category.pk for category in links[0].menu_subcategories],
            [visible_child.pk],
        )
