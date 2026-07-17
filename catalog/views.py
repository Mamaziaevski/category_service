from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination

from catalog.filters import ProductFilter
from catalog.models import Category, Product, ProductImage
from catalog.serializers import CategorySerializer, ProductSerializer, ProductImageSerializer


class StandardResultsPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


@extend_schema(tags=['Category'])
class CategoryViewSet(viewsets.ModelViewSet):
    """CRUD категорий + поиск по названию."""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = StandardResultsPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['category_name']
    ordering_fields = ['category_name', 'id']
    ordering = ['category_name']


@extend_schema(tags=['Product'])
class ProductViewSet(viewsets.ModelViewSet):
    """
    CRUD продуктов.

    - Поиск: ?search=слово (по названию, описанию, артикулу)
    - Фильтрация: ?category=1&is_official=true&min_price=10&max_price=500&owner=3
    - Сортировка: ?ordering=price / ?ordering=-created_date
    - Пагинация: ?page=2&page_size=20
    """
    queryset = Product.objects.select_related('category').prefetch_related('images').all()
    serializer_class = ProductSerializer
    pagination_class = StandardResultsPagination
    filterset_class = ProductFilter
    search_fields = ['product_name', 'description', 'article_number']
    ordering_fields = ['price', 'created_date', 'product_name']
    ordering = ['-created_date']


@extend_schema(tags=['ProductImage'])
class ProductImageViewSet(viewsets.ModelViewSet):
    """CRUD изображений продукта."""
    queryset = ProductImage.objects.select_related('product').all()
    serializer_class = ProductImageSerializer
    pagination_class = StandardResultsPagination
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['id']

    def get_queryset(self):
        qs = super().get_queryset()
        product_id = self.request.query_params.get('product')
        if product_id:
            qs = qs.filter(product_id=product_id)
        return qs
