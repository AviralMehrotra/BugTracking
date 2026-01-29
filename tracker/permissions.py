from rest_framework import permissions
from .models import User

class TicketPermission(permissions.BasePermission):
    """
    Custom permission to handle all ticket access rules.
    """
    
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
            
        # Everyone authenticated can list and retrieve (filtered by queryset/object perm)
        if view.action in ['list', 'retrieve']:
            return True
            
        # Reporters can create
        if view.action == 'create':
            return request.user.role == User.Role.REPORTER
            
        # Developers and Managers can update and delete
        if view.action in ['update', 'partial_update', 'destroy']:
            return request.user.role in [User.Role.DEVELOPER, User.Role.MANAGER]
            
        return False

    def has_object_permission(self, request, view, obj):
        user = request.user
        
        # Developer and Manager can view all and update
        if user.role in [User.Role.DEVELOPER, User.Role.MANAGER]:
            return True
            
        # Reporter can only view their own tickets
        if user.role == User.Role.REPORTER:
            return obj.created_by == user
            
        return False
