from rest_framework.pagination import PageNumberPagination
from product.models import Product

class ProductPagination(PageNumberPagination):
    page_size = 2