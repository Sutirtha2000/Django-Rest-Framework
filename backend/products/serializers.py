from rest_framework import serializers
from rest_framework.reverse import reverse

from api.serializers import UserPublicSerializer
from .models import Product
from .validators import validate_title, validate_title_no_hello, unique_product_title


class ProductInlineSerializer(serializers.Serializer):
    url = serializers.HyperlinkedIdentityField(
        view_name='product-detail',
        lookup_field='pk',
        read_only=True
    )
    title = serializers.CharField(read_only=True)


class ProductSerializer(serializers.ModelSerializer):
    # owner = UserPublicSerializer(source='user', read_only=True)
    # related_products = ProductInlineSerializer(source='user.product_set.all', read_only=True, many=True)
    # my_discount = serializers.SerializerMethodField(read_only=True)
    official_price = serializers.SerializerMethodField(read_only=True)
    url = serializers.SerializerMethodField(read_only=True)
    edit_url = serializers.HyperlinkedIdentityField(
        view_name='product-edit',
        lookup_field = 'pk'
    )
    email = serializers.EmailField(write_only=True)
    title = serializers.CharField(validators=[validate_title, validate_title_no_hello, unique_product_title])
    # name = serializers.CharField(source='title', read_only=True)
    body = serializers.CharField(source='content')
    class Meta:
        model = Product
        fields = [
            # 'owner',
            'email',
            'edit_url',
            'url',
            'pk',
            # 'name',
            'title',
            # 'content',
            'body',
            'price',
            # 'my_discount',
            'official_price',
            'path',
            # 'related_products'
        ]
    
    # def validate_title(self, value):
    #     request = self.context.get('request')
    #     user = request.user
    #     qs = Product.objects.filter(user=user, title__iexact=value)
    #     if qs.exists():
    #         raise serializers.ValidationError(f"{value} already exists !!!")
    #     return value
    
    # def create(self, validated_data):
    #     email = validated_data.pop('email')
    #     obj = super().create(validated_data)
    #     print(email, obj)
    #     return obj
    
    # def update(self, instance, validated_data):
    #     email = validated_data.pop('email')
    #     instance.title = validated_data.get('title')
    #     return super().update(instance, validated_data)
    
    def get_url(self, obj):
        request = self.context.get('request')
        if request is None:
            return None
        return reverse('product-detail', kwargs={
            'pk': obj.pk
        }, request=request)

    # def get_my_discount(self, obj):
    #     try:
    #         return obj.sale_price
    #     except:
    #         return None
    
    def get_official_price(self, obj):
        try:
            return obj.get_discount()
        except:
            return None