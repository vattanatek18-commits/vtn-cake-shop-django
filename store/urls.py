from django.urls import path
from . import views

urlpatterns = [
    path('', views.cake_list, name='cake_list'),
    path('order/<int:cake_id>/', views.order_cake, name='order_cake'),
]
