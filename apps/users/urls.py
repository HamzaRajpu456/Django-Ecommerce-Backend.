from .views import RegisterView, CustomLoginView, VendorOnlyView
from django.urls import path




urlpatterns = [
    path('register/', RegisterView.as_view(), name = 'register'),
    path('login/', CustomLoginView.as_view(), name = 'login'),
    path('vendor-test/', VendorOnlyView.as_view(), name = 'vendor-test'),

]

