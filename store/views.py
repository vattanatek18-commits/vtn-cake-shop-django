from django.shortcuts import get_object_or_404, redirect, render
from .models import Cake, Order


def cake_list(request):
    cakes = Cake.objects.all()
    return render(request, 'store/cake_list.html', {'cakes': cakes})


def order_cake(request, cake_id):
    cake = get_object_or_404(Cake, pk=cake_id)
    if request.method == 'POST':
        Order.objects.create(
            cake=cake,
            customer_name=request.POST.get('customer_name', ''),
            phone=request.POST.get('phone', ''),
            quantity=int(request.POST.get('quantity', 1)),
        )
        return render(request, 'store/order_success.html', {'cake': cake})
    return render(request, 'store/order_form.html', {'cake': cake})



# Create your views here.
