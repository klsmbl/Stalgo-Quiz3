from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .products import products

@api_view(['GET'])
def getRoutes(request):
    routes = [
        '/api/products/',
        '/api/products/create/',
        '/api/products/upload/',
        '/api/products/<id>/',
        '/api/products/<id>/reviews/',
        '/api/products/top/',
        '/api/products/<id>/delete/',
        '/api/products/<id>/update/',
    ]
    return Response(routes)

@api_view(['GET'])
def getProducts(request):
    return Response(products)

@api_view(['POST'])
def createProduct(request):
    """Create a new product"""
    data = request.data
    product = {
        'id': len(products) + 1,
        'name': data.get('name', 'Product Name'),
        'price': data.get('price', 0),
        'description': data.get('description', ''),
        'rating': 0,
        'reviews': []
    }
    products.append(product)
    return Response(product)

@api_view(['POST'])
def uploadProduct(request):
    """Handle product upload"""
    return Response({'message': 'Product uploaded successfully'})

@api_view(['GET'])
def getTopProducts(request):
    """Get top rated products"""
    sorted_products = sorted(products, key=lambda x: x.get('rating', 0), reverse=True)
    return Response(sorted_products[:5])

@api_view(['GET'])
def getProduct(request, pk):
    """Get a single product by ID"""
    for product in products:
        if product['id'] == int(pk):
            return Response(product)
    return Response({'detail': 'Product not found'}, status=404)

@api_view(['GET'])
def getProductReviews(request, pk):
    """Get reviews for a specific product"""
    for product in products:
        if product['id'] == int(pk):
            return Response(product.get('reviews', []))
    return Response({'detail': 'Product not found'}, status=404)

@api_view(['DELETE'])
def deleteProduct(request, pk):
    """Delete a product"""
    global products
    products = [p for p in products if p['id'] != int(pk)]
    return Response({'message': 'Product deleted successfully'})

@api_view(['PUT'])
def updateProduct(request, pk):
    """Update a product"""
    data = request.data
    for product in products:
        if product['id'] == int(pk):
            product.update(data)
            return Response(product)
    return Response({'detail': 'Product not found'}, status=404)

