from django.shortcuts import render

from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta

from .models import MedicationDose, WellnessLog
from .serializers import MedicationDoseSerializer, WellnessLogSerializer
from .permissions import IsOwner
from .utils import next_scheduled_date, compute_analytics



class OwnerQuerysetMixin:
    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)


class MedicationDoseViewSet(OwnerQuerysetMixin, viewsets.ModelViewSet):
    queryset = MedicationDose.objects.all()
    serializer_class = MedicationDoseSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    @action(detail=False, methods=['get'])
    def reminders(self, request):
        last = self.get_queryset().order_by('-taken_at').first()
        if not last:
            return Response({
                "has_history": False,
                "message": "No medication history yet.",
                "next_scheduled_date": None,
                "status": "no-data"
            })
        next_date = next_scheduled_date(last.taken_at)
        status_flag = "on-track" if timezone.now() < next_date else "overdue"
        return Response({
            "has_history": True,
            "last_taken_at": last.taken_at,
            "next_scheduled_date": next_date,
            "status": status_flag
        })

    @action(detail=False, methods=['get'])
    def analytics(self, request):
        doses = self.get_queryset().order_by('-taken_at')
        logs = WellnessLog.objects.filter(user=request.user).order_by('-date')
        data = compute_analytics(doses, logs)
        return Response(data)


class WellnessLogViewSet(OwnerQuerysetMixin, viewsets.ModelViewSet):
    queryset = WellnessLog.objects.all()
    serializer_class = WellnessLogSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
