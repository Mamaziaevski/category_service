import django_filters

from catalog.models import Product


class ProductFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    category = django_filters.NumberFilter(field_name='category__id')
    category_name = django_filters.CharFilter(field_name='category__category_name', lookup_expr='icontains')
    is_official = django_filters.BooleanFilter(field_name='is_official')
    owner = django_filters.NumberFilter(field_name='owner')
    created_after = django_filters.DateTimeFilter(field_name='created_date', lookup_expr='gte')
    created_before = django_filters.DateTimeFilter(field_name='created_date', lookup_expr='lte')

    class Meta:
        model = Product
        fields = [
            'category', 'category_name', 'is_official', 'owner',
            'min_price', 'max_price', 'created_after', 'created_before',
        ]
