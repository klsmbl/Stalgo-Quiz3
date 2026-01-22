from django.urls import path
from . import views

urlpatterns = [
    path('', views.getRoutes, name="routes"),
    path('products/', views.getProducts, name="products"),
    path('products/create/', views.createProduct, name="create-product"),
    path('products/upload/', views.uploadProduct, name="upload-product"),
    path('products/top/', views.getTopProducts, name="top-products"),
    path('products/<str:pk>/', views.getProduct, name="product"),
    path('products/<str:pk>/reviews/', views.getProductReviews, name="product-reviews"),
    path('products/<str:pk>/delete/', views.deleteProduct, name="delete-product"),
    path('products/<str:pk>/update/', views.updateProduct, name="update-product"),
]