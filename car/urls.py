from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('create-car', views.create_car, name='car_create'),
    path('update-car/<int:pk>', views.update_car, name='car_update'),
    path('delete-car/<int:pk>', views.delete_car, name='car_delete'),
]
