from django.urls import path
from rest_framework.routers import DefaultRouter, SimpleRouter

from myapp.product.views import CategoryView

router = SimpleRouter()
# router.register('categories', 'product.views.CategoryViewSet',basename='category')
router.register('products', 'product.views.ProductViewSet',basename='product')


urlpatterns = [
    path('categories/', CategoryView.as_view()),
    path('categories/<int:pk>/', CategoryView.as_view()),
]