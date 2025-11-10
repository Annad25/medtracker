from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MedicationDoseViewSet, WellnessLogViewSet

router = DefaultRouter()
router.register(r'medications', MedicationDoseViewSet, basename='medications')
router.register(r'wellness', WellnessLogViewSet, basename='wellness')

urlpatterns = [
    path('', include(router.urls)),
]
