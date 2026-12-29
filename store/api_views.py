from rest_framework import generics
from .models import Cake, Order
from .serializers import CakeSerializer, OrderSerializer

class CakeListCreateAPIView(generics.ListCreateAPIView):
    queryset = Cake.objects.all()
    serializer_class = CakeSerializer

class CakeDetailalAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cake.objects.all()
    serializer_class = CakeSerializer

class OrderListCreateAPIView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

