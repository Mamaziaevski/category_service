from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    category_image = models.ImageField(upload_to='categories/', null=True, blank=True)
    category_name = models.CharField(max_length=255)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['category_name']

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
    )
    product_name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    article_number = models.CharField(max_length=64, unique=True)
    is_official = models.BooleanField(default=False)
    video = models.URLField(null=True, blank=True)
    description = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    # id владельца из user_service (микросервисы не имеют общей БД пользователей)
    owner = models.IntegerField()

    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return f'{self.product_name} ({self.article_number})'


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
    )
    product_image = models.ImageField(upload_to='products/')

    def __str__(self):
        return f'Image for {self.product.product_name}'
