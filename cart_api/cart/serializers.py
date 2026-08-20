from rest_framework import serializers

from .models import Cart, CartItem, Product


class AddCartItemSerializer(serializers.Serializer):
    product_id = serializers.PrimaryKeyRelatedField(
        source='product',
        queryset=Product.objects.all(),
    )
    quantity = serializers.IntegerField(min_value=1)

    def validate(self, attrs):
        cart, _ = Cart.objects.get_or_create(user=self.context['request'].user)
        existing = CartItem.objects.filter(
            cart=cart,
            product=attrs['product'],
        ).first()
        final_quantity = (existing.quantity if existing else 0) + attrs['quantity']
        if final_quantity > attrs['product'].stock:
            raise serializers.ValidationError({
                'quantity': 'The final quantity exceeds available stock.'
            })
        attrs['cart'] = cart
        return attrs

    def create(self, validated_data):
        cart = validated_data.pop('cart')
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=validated_data['product'],
            defaults={'quantity': validated_data['quantity']},
        )
        if not created:
            item.quantity += validated_data['quantity']
            item.save(update_fields=['quantity'])
        return item


class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_name', 'quantity']
        read_only_fields = ['id', 'product', 'product_name']

    def validate_quantity(self, value):
        if value > self.instance.product.stock:
            raise serializers.ValidationError(
                'The requested quantity exceeds available stock.'
            )
        return value
