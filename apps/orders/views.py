from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer
from rest_framework.permissions import IsAuthenticated, IsAuthenticated
from apps.cart.models import Cart, CartItem
from django.db import transaction
from rest_framework import status

from django.core.mail import send_mail


# Create your views here.


class CreateOrderView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        with transaction.atomic():

            cart = Cart.objects.get(user = request.user)
            cart_items = cart.items.all()

            if not cart_items.exists:
                return Response(
                    {'Error': 'Your Cart is Empty'},
                    status = status.HTTP_400_BAD_REQUEST
                    )
            
            
            for item in cart.items.all():

                if item.quantity > item.product.stock:

                    return Response(
                        {'Error': f"Not Enough Stock for {item.product.name}"
                        },
                        status = status.HTTP_400_BAD_REQUEST
                    )

            order = Order.objects.create(user = request.user)

            total = 0

            for item in cart_items:

                OrderItem.objects.create(

                    order = order,
                    product = item.product,
                    quantity = item.quantity,
                    price = item.product.price
                )    

                item.product.stock -= item.quantity
                item.product.save()

                total += item.product.price * item.quantity

            order.total_price = total
            order.save()

            cart.items.all().delete()


            send_mail(

                'Order_Confirmed',
                'Your Order has been Placed Successfully',
                'hamzarajput7896@gmail.com',
                [request.user.email],
            
            )
            

            return Response(

                {

                  'Message': 'Order Created Successfully', 
                  'order_id': order.id,
                  'total_price': total
                
                },
                 status = status.HTTP_201_CREATED
            )




class OrderHistoryView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        orders = Order.objects.filter(user = request.user)
        serializer = OrderSerializer(orders, many = True)


        return Response(serializer.data)
    

