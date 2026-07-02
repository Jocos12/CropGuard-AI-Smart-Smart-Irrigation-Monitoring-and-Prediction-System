from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import SensorReading
from .serializers import SensorReadingSerializer


class SensorReadingAPIView(APIView):

    def get(self, request):

        readings = SensorReading.objects.all()

        serializer = SensorReadingSerializer(
            readings,
            many=True
        )

        return Response(serializer.data)


    def post(self, request):

        serializer = SensorReadingSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )