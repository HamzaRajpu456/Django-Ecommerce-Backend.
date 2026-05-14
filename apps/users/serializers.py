from rest_framework import serializers
from .models import User

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only = True)

    class Meta :
        
        model = User
        fields = ['username', 'email', 'password', 'role']


        def create(self, validated_data):
            user = User.objects.create_user(

                username = validated_data['username'],
                email = validated_data['email'],
                password = validated_data['password'],
                role = validated_data['role', 'customer']

            )
            return user
        


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    
    def validate(self, attrs):
        data = super().validate(attrs)
        
        data['username'] = self.user.username
        data['role'] = self.user.role
        
        return data
    