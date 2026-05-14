from django.urls import path
from .views import AddToCartView, CartDetailView, RemoveCartItemView, UpdateCartItemView



urlpatterns = [

    path('cart/add/', AddToCartView.as_view(), name = 'add to cart'),
    path('cart/', CartDetailView.as_view(), name = 'cart detail'),
    path('cart/remove/<int:item_id>/', RemoveCartItemView.as_view(), name = 'remove cart item'),
    path('cart/update/<int:item_id>/', UpdateCartItemView.as_view(), name = 'update cart item'),

]