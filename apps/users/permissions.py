from rest_framework.permissions import BasePermission


class UserPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in ['PUT', 'PATCH']:
            return request.user.is_authenticated
        return True

    def has_object_permission(self, request, view, obj):
        if request.method in ['PUT', 'PATCH']:
            return request.user.is_staff or obj == request.user
        return True


class UserProfilePermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated

