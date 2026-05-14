from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import RegisterSerializer
from .models import User

from .permissions import IsVendor
from .serializers import CustomTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView



# Create your views here.

class RegisterView(CreateAPIView):

    queryset = User.objects.all()
    serializer_class = RegisterSerializer




class CustomLoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer





class VendorOnlyView(APIView):
    permission_classes = [IsVendor]

    def get(self,request):
        return Response ({"message": "Welcome Vendor"})
    
