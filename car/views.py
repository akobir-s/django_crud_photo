from django.shortcuts import render, redirect, get_object_or_404
from .models import Car, Brand


def car_list(request):
    cars = Car.objects.all()

    return render(request, 'car/list.html', {'cars':cars})


def create_car(request):
    brands = Brand.objects.all()
    if request.method == 'POST':
        
        Car.objects.create(
            brand_id = request.POST.get('brand_id'),
            model = request.POST.get('model'),
            price = request.POST.get('price'),
            year = request.POST.get('year'),
            photo = request.FILES.get('photo'),
        )
        return redirect('car_list')

    return render(request, 'car/create.html', {'brands': brands})

def update_car(request, pk):

    brands = Brand.objects.all()
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':

            car.brand_id = request.POST.get('brand_id')
            car.model = request.POST.get('model')
            car.year = request.POST.get('year')
            car.price = request.POST.get('price')

            if request.FILES.get('photo'):
                 car.photo = request.FILES.get('photo')

            car.save()
        
            return redirect('car_list')

    return render(request, 'car/update.html', {'brands': brands, 'car': car})


def delete_car(request, pk):

   
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        car.delete()
        
        return redirect('car_list')

    return render(request, 'car/delete.html', {'car': car})
