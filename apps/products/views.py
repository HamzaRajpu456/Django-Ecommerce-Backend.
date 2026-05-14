from rest_framework.viewsets import ModelViewSet
from .models import Product , Category
from .serializers import ProductSerializer, CategorySerializer
from apps.users.permissions import IsVendor, IsAdmin

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

# Create your views here.


class ProductViewSet(ModelViewSet):


    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['category']
    search_fields = ['name', 'description']


    def get_permissions(self):

        if self.action == 'create':
            return [IsVendor()]
        
        elif self.action in ['update', 'destroy']:
            return [IsVendor(), IsAdmin()]
        
        return []
    
    def perform_create(self,serializer):
        serializer.save(vendor = self.request.user)


        
