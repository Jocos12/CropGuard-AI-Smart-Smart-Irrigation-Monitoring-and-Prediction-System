from django.urls import path
from .views import predict_irrigation

urlpatterns = [
    path('predict/', predict_irrigation, name='predict_irrigation'),
]