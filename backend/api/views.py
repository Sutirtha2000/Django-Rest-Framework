from django.shortcuts import render
from rest_framework.response import Response
from django.forms.models import model_to_dict
from rest_framework.decorators import api_view

import json
from products.models import Product
from products.serializers import ProductSerializer
# Create your views here.


# @api_view(['GET'])
# def api_home(request, *args, **kwargs):
#     product = Product.objects.all().order_by("?").first()
#     data = {}
#     if product:
#         data = model_to_dict(products, fields=['id', 'title', 'price'])
#         data = ProductSerializer(product, many=False)
#     return Response(data.data)


@api_view(['POST'])
def api_home(request, *args, **kwargs):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        print(serializer.data)
        data = serializer.data
        return Response(data)