from rest_framework import serializers

from myapp.product.models import Product, Category, ProductImage


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'description')


class CategoryWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'description')


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Product
        fields = ('id', 'name', 'price', 'quantity', 'category_name', 'description')


class ProductDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Product
        fields = ('id', 'name', 'price', 'quantity', 'category_name', 'description', 'created_at', 'updated_at')


class ProductWriteSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False
    )

    class Meta:
        model = Product
        fields = ('name', 'price', 'quantity', 'category_id', 'description')

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('id', 'image_key', 'order')
        validators = [
            serializers.UniqueTogetherValidator(
                queryset=ProductImage.objects.all(),
                fields=['product', 'order'],
                message='Thứ tự ảnh đã tồn tại trong sản phẩm này'
            )
        ]

class ProductImageWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('image_key', 'order')

class ProductSearchSerializer(serializers.Serializer):
    name = serializers.CharField(required=False, max_length=255, default=None)
    min_price = serializers.DecimalField(required=False, max_digits=10, decimal_places=2, default=None)
    max_price = serializers.DecimalField(required=False, max_digits=10, decimal_places=2, default=None)
    quantity = serializers.IntegerField(required=False, min_value=0, default=None)
