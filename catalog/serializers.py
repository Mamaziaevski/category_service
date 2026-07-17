from rest_framework import serializers

from catalog.models import Category, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(source='products.count', read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image', 'products_count']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'product', 'product_image']


class ProductImageNestedSerializer(serializers.ModelSerializer):
    """Только для чтения — используется внутри ProductSerializer."""

    class Meta:
        model = ProductImage
        fields = ['id', 'product_image']


class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageNestedSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.category_name', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'category_name', 'product_name', 'price',
            'article_number', 'is_official', 'video', 'description',
            'created_date', 'owner', 'images',
        ]
        read_only_fields = ['id', 'created_date']

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError('Цена не может быть отрицательной.')
        return value
