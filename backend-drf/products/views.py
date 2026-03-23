from django.shortcuts import render
from . models import Product
from rest_framework import generics
from . serializers import ProductSerializer
from rest_framework.views import APIView

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer

class ProductDetail(generics.RetrieveAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    lookup_field = 'pk'
