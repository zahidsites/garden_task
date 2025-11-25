from django.urls import path, include
from rest_framework_nested import routers
from product.views import CategoryView, ProductView, ReviewView
from order.views import CartView, CartItemviewSet

router = routers.DefaultRouter()
router.register('products', ProductView, basename='product')
router.register('categories', CategoryView, basename='category')
router.register('carts', CartView, basename='cart')

product_router = routers.NestedDefaultRouter(router, 'products', lookup='product')
product_router.register('reviews', ReviewView, basename='product-review')

cart_router = routers.NestedDefaultRouter(router, 'carts', lookup='cart')
cart_router.register('items', CartItemviewSet, basename='cart-items')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(product_router.urls)),
    path('', include(cart_router.urls))
]
