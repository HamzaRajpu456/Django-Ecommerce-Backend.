from rest_framework.permissions import BasePermission

class IsVendor(BasePermission):

    def has_permission(self, request, view):

        return request.user.role == 'vendor'
    


class IsCustomer(BasePermission):

    def has_permission(self, request, view):

        return request.user.role == 'customer'



class IsAdmin(BasePermission):

    def has_object_permission(self, request, view, obj):

        return obj.user == request.user
    

