from django.urls import path
from .views import SensorReadingAPIView

urlpatterns = [
    path("readings/", SensorReadingAPIView.as_view(), name="sensor-readings"),
]