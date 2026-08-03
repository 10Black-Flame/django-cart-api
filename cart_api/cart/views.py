from itertools import product

from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import CartItem, Product
from .serializers import CartItemSerializer

# Create your views here.
@api_view(['POST'])
def add_item(request):
    product_id = request.data.get('product_id')
    quantity = int(request.data.get('quantity', 1)) 

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response(
            {"error": "Product does not exist."},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if quantity > product.stock:
        return Response(
            {"error": "Insufficient stock."},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    cart_item, created = CartItem.objects.get_or_create(
        product=product,
    )

    if not created:
        cart_item.quantity += quantity
    else:
        cart_item.quantity = quantity

    cart_item.save()

    return Response(
     CartItemSerializer(cart_item).data,
    status=status.HTTP_201_CREATED
)

@api_view(['PUT'])
def update_item(request, item_id):

    try:
        cart_item = CartItem.objects.get(id=item_id)
    except CartItem.DoesNotExist:
        return Response(
            {'error': 'Cart item not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    quantity = int(request.data.get('quantity'))

    if quantity > cart_item.product.stock:
        return Response(
            {'error': 'Insufficient stock'},
            status=status.HTTP_400_BAD_REQUEST
        )

    cart_item.quantity = quantity
    cart_item.save()

    return Response(
        CartItemSerializer(cart_item).data
    )

@api_view(['DELETE'])
def remove_item(request, item_id):

    try:
        cart_item = CartItem.objects.get(id=item_id)
    except CartItem.DoesNotExist:
        return Response(
            {'error': 'Cart item not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    cart_item.delete()

    return Response(
        {'message': 'Item removed'}
    )

@api_view(['GET'])
def get_cart(request):

    items = CartItem.objects.all()

    serializer = CartItemSerializer(
        items,
        many=True
    )

    return Response(serializer.data)