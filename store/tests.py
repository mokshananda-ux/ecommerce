from django.test import RequestFactory, SimpleTestCase, TestCase
from django.urls import resolve, reverse

from category.models import Category
from store.models import Product
from store.views import store


class StoreUrlTests(SimpleTestCase):
    def test_product_detail_url_is_registered(self):
        url = reverse('product_detail', args=[1])

        self.assertEqual(url, '/store/product/1/')
        self.assertEqual(resolve(url).url_name, 'product_detail')

    def test_category_url_resolves_at_root(self):
        url = reverse('products_by_category', args=['blusas'])

        self.assertEqual(url, '/blusas/')
        self.assertEqual(resolve(url).url_name, 'products_by_category')


class ParentCategoryProductsTests(TestCase):
    def test_parent_category_page_includes_available_products_from_active_children(self):
        parent = Category.objects.create(name="Clothing", slug="clothing")
        child = Category.objects.create(
            name="Shirts",
            slug="shirts",
            parent=parent,
        )
        inactive_child = Category.objects.create(
            name="Inactive shirts",
            slug="inactive-shirts",
            parent=parent,
            is_active=False,
        )
        Product.objects.create(
            sku="SKU-AVAILABLE",
            name="Available shirt",
            slug="available-shirt",
            price="10.00",
            category=child,
            is_available=True,
        )
        Product.objects.create(
            sku="SKU-PARENT",
            name="Product assigned to parent",
            slug="parent-product",
            price="10.00",
            category=parent,
            is_available=True,
        )
        Product.objects.create(
            sku="SKU-UNAVAILABLE",
            name="Unavailable shirt",
            slug="unavailable-shirt",
            price="10.00",
            category=child,
            is_available=False,
        )
        Product.objects.create(
            sku="SKU-INACTIVE-CHILD",
            name="Product in inactive child",
            slug="inactive-child-product",
            price="10.00",
            category=inactive_child,
            is_available=True,
        )

        response = store(
            RequestFactory().get("/store/"),
            category_slug=parent.slug,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Available shirt")
        self.assertNotContains(response, "Product assigned to parent")
        self.assertNotContains(response, "Unavailable shirt")
        self.assertNotContains(response, "Product in inactive child")
