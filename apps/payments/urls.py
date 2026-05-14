from .views import CreatePaymentView
from django.urls import path


urlpatterns = [

    path('pay/', CreatePaymentView.as_view(), name = 'create-payment'),
]