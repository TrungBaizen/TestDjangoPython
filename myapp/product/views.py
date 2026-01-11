from rest_framework import viewsets , mixins, generics
from rest_framework.decorators import action
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.response import Response

from myapp.product.filters import CategoryFilter, ProductFilter
from myapp.product.models import Product, Category
from myapp.product.serializers import ProductListSerializer, ProductDetailSerializer, ProductWriteSerializer, \
    CategoryListSerializer, CategoryWriteSerializer, ProductSearchSerializer


# class CategoryViewSet(viewsets.ModelViewSet):
#     queryset = Category.objects.all()
#     # permission_classes = [IsAuthenticatedOrReadOnly]
#     filterset_class = CategoryFilter
#     search_fields = ['name']
#     ordering_fields = ['name']
#
#     def get_serializer_class(self):
#         serializer_map = {
#             'list': CategoryListSerializer,
#             'retrieve': CategoryListSerializer,
#             'create': CategoryWriteSerializer,
#             'update': CategoryWriteSerializer,
#         }
#         return serializer_map.get(self.action, CategoryListSerializer)
#
#     def destroy(self, request, *args, **kwargs):
#         raise MethodNotAllowed('DELETE')

class CategoryView(mixins.ListModelMixin,mixins.CreateModelMixin,mixins.UpdateModelMixin,generics.GenericAPIView):
    queryset = Category.objects.all()
    # permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_class = CategoryFilter
    search_fields = ['name']
    ordering_fields = ['name']

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CategoryListSerializer
        elif self.request.method in ['POST', 'PUT', 'PATCH']:
            return CategoryWriteSerializer
        return CategoryListSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

class ProductView(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category')
    # permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_class = ProductFilter
    search_fields = ['name', 'price', 'category_name']
    ordering_fields = ['name', 'price', 'quantity']
    FILTER_MAPPING = {
        'name': 'name__icontains',
        'min_price': 'price__gte',
        'max_price': 'price__lte',
    }

    def get_serializer_class(self):
        serializer_map = {
            'list': ProductListSerializer,
            'retrieve': ProductDetailSerializer,
            'create': ProductWriteSerializer,
            'update': ProductWriteSerializer,
        }
        return serializer_map.get(self.action, ProductListSerializer)

    @action(detail=False,methods=['post'])
    def search(self, request):
        serializer = ProductSearchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        qs = self.get_queryset()
        for field , value in serializer.validated_data.items():
            lookup = self.FILTER_MAPPING.get(field)
            if lookup:
                qs = qs.filter(**{lookup : value})
        return Response(ProductListSerializer(qs, many=True).data)
