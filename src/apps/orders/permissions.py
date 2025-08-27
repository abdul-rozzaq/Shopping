from rest_framework.permissions import IsAuthenticated, BasePermission, SAFE_METHODS

from apps.accounts.models.user import UserRoles


class CanCreateOrder(BasePermission):
    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return request.user.is_authenticated and request.user.role in [UserRoles.CLIENT, UserRoles.ADMIN]


class CanEditOrDeleteOrder(IsAuthenticated):
    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return True

        is_siteadmin = request.user.is_staff or request.user.is_superuser

        return request.user == obj.client or request.user.role == UserRoles.ADMIN or is_siteadmin
