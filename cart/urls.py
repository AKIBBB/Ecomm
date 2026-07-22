from django.urls import path
from .views import AddToCart,CartItems,AddCupon
from django.views import View
urlpatterns = [
    path('cart/',CartItems.as_view(),name='cart'),
    path('add_to_cart/<int:product_id>/',AddToCart.as_view(),name="add_to_cart"),
    path('add_cupon/', AddCupon.as_view(),name='add_cupon'),
]
