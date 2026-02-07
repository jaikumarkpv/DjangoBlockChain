from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "admin"

class IsUniversity(BasePermission):
    def has_permission(self,request,view):
        return request.user.role == "university"

class IsVerifier(BasePermission):
    def has_permission(self,request,view):
        return request.user.role == "verifier"
    
    