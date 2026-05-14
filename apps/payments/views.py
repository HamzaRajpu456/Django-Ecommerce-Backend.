
import uuid

from rest_framework.views import APIView
from .models import Payment
from .serializers import PaymentSerializer

from apps.orders.models import Order
from rest_framework.response import Response

from rest_framework.permissions import IsAuthenticated
import uuid

# Create your views here.


class CreatePaymentView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        order_id = request.data.get('order_id')
        order = Order.objects.get(id = order_id)

        payment = Payment.objects.create(

            order = order,
            user = request.user,
            amount = order.total_price,
            status = 'pending'
         )
        
        payment.transaction_id = str(uuid.uuid4())
        payment.status = 'completed'
        payment.save()

        order.status = 'paid'
        order.save()

        return Response({

            'Message': 'Payment Successful', 
            'Transaction_ID': payment.transaction_id,
            'order_status': order.status            
        })

