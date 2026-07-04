import numpy as np
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import SensorData, Prediction
from .ml import model


@api_view(['POST'])
def predict_irrigation(request):

    data = request.data

    # 1. Extract sensor values
    temperature = data['temperature']
    humidity = data['humidity']
    soil_moisture = data['soil_moisture']
    rain_probability = data['rain_probability']

    # 2. Save sensor data
    sensor = SensorData.objects.create(
        temperature=temperature,
        humidity=humidity,
        soil_moisture=soil_moisture,
        rain_probability=rain_probability
    )

    # 3. Prepare input for ML model
    features = np.array([[
        temperature,
        humidity,
        soil_moisture,
        rain_probability
    ]])

    # 4. Predict future soil moisture
    predicted_moisture = model.predict(features)[0]

    # 5. Decide irrigation
    THRESHOLD = 40

    irrigation_needed = predicted_moisture < THRESHOLD

    # 6. Save prediction
    prediction = Prediction.objects.create(
        sensor=sensor,
        predicted_moisture=predicted_moisture,
        irrigation_needed=irrigation_needed
    )

    # 7. Return response
    return Response({
        "sensor_id": sensor.id,
        "predicted_moisture": predicted_moisture,
        "irrigation_needed": irrigation_needed
    })