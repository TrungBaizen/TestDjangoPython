import uuid

from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(
        max_length=255,
        unique=True,
        error_messages={'unique': 'Tên thương hiệu đã tồn tại',
                        'blank': 'Tên thương hiệu không để trống'}
    )
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'categories'
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

class Product(models.Model):
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(
        max_length=255,
        unique=True,
        error_messages={'unique': 'Tên sản phẩm đã tồn tại',
                        'blank': 'Tên sản phẩm không để trống'}
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0.00)],
        error_messages={'invalid': 'Giá phải lớn hơn hoặc bằng 0 và theo định dạng xx.xx'}
    )
    quantity = models.PositiveSmallIntegerField(
        default=0,
        error_messages={'invalid': 'Số lượng phải là số nguyên dương và lớn hơn hoặc bằng 0'}
    )
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'products'
        verbose_name = 'product'
        verbose_name_plural = 'products'

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image_key = models.CharField(max_length=255, error_messages={'blank': 'Image_key không để trống'})
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'product_images'
        verbose_name = 'Product Image'
        verbose_name_plural = 'Product Images'
        ordering = ['order']
        constraints = [models.UniqueConstraint(fields=['product', 'order'], name='unique_product_image_order')]

        def __str__(self):
            return f"{self.product.name} - {self.image_key} - {self.order}"
