from django.db import models


class SensorData(models.Model):
    temperature = models.FloatField()
    humidity = models.FloatField()
    soil_moisture = models.FloatField()
    rain_probability = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sensor Reading {self.id}"


class Prediction(models.Model):
    sensor = models.ForeignKey(
        SensorData,
        on_delete=models.CASCADE
    )

    predicted_moisture = models.FloatField()

    irrigation_needed = models.BooleanField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction {self.id}"