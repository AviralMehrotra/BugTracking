from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Ticket, User, TicketStatusHistory
from .serializers import TicketSerializer
from .permissions import TicketPermission

class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated, TicketPermission]

    def get_queryset(self):
        user = self.request.user
        if user.role == User.Role.REPORTER:
            return Ticket.objects.filter(created_by=user)
        return Ticket.objects.all()

    def perform_update(self, serializer):
        instance = serializer.instance
        old_status = instance.status
        new_status = serializer.validated_data.get('status')
        
        # Save the ticket first
        serializer.save()
        
        # If status changed, create history record
        if new_status and old_status != new_status:
            TicketStatusHistory.objects.create(
                ticket=instance,
                old_status=old_status,
                new_status=new_status,
                changed_by=self.request.user
            )
