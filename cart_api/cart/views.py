from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Cart, CartItem
from .serializers import AddCartItemSerializer, CartItemSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_item(request):
    serializer = AddCartItemSerializer(
        data=request.data,
        context={'request': request},
    )
    serializer.is_valid(raise_exception=True)
    item = serializer.save()
    return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_item(request, item_id):
    item = get_object_or_404(
        CartItem.objects.select_related('product').filter(cart__user=request.user),
        id=item_id,
    )
    serializer = CartItemSerializer(data=request.data, instance=item)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def remove_item(request, item_id):
    item = get_object_or_404(
        CartItem.objects.filter(cart__user=request.user),
        id=item_id,
    )
    item.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('product').all()
    return Response(CartItemSerializer(items, many=True).data)
