from rest_framework.permissions import BasePermission
class IsOwnerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True  # attendants can view
        return request.user.is_staff  # only owners (marked staff) can create/edit/d
    

class IsOwnerOrAttendant(BasePermission):
    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTION'):
            return super().has_permission(request, view)