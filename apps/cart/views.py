from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from rest_framework.permissions import IsAuthenticated
from apps.products.models import Product


# Create your views here.


class AddToCartView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)



        try :
            product = Product.objects.get(id = product_id)
        
        except Product.DoesNotExist:
            return Response({'error':'Product not Found!'}, status = status.HTTP_404_NOT_FOUND)
        

        cart, created = Cart.objects.get_or_create(user = request.user)
        cart_item, created = CartItem.objects.get_or_create(cart = cart, product = product)


        if not created:
            cart_item.quantity += int(quantity)

        else:
            cart_item.quantity = int(quantity)

        cart_item.save()

        serializer = CartSerializer(cart)

        return Response(serializer.data, status = status.HTTP_200_OK)



class CartDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,request):

        cart = Cart.objects.get(user = request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)
    


class RemoveCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self,request, item_id):

        item = CartItem.objects.get(id = item_id)
        item.delete()

        return Response({'Message': 'Item Removed from Cart!'})
    


class UpdateCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):

        quantity = request.data.get('quantity')

        item = CartItem.objects.get(id = item_id)
        item.quantity = quantity
        item.save()

        return Response({'Message': 'Cart Item Updated1'})
    
