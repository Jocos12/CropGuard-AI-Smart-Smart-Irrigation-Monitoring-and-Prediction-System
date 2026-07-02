from django.db import models
from iot_device.models import SensorReading


class Prediction(models.Model):

    sensor_reading = models.OneToOneField(
        SensorReading,
        on_delete=models.CASCADE
    )

    irrigation_needed = models.BooleanField()

    confidence = models.FloatField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Prediction for Reading {self.sensor_reading.id}"
    

    #  we use a OneToOneField because each sensor reading should have one prediction.