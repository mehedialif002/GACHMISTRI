from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Plants
from .serializers import PlantSerializer
from django.conf import settings

# Create your views here.
@api_view(['GET', 'POST', 'DELETE'])
def plant_list(request,id=None):
    if request.method == 'GET':
        if id is not None:
            try:
                plant = Plants.objects.get(id=id)
                serializer = PlantSerializer(plant)
                return Response(serializer.data)
            except Plants.DoesNotExist:
                return Response({'error': 'Plant not found'}, status=404)
        plants = Plants.objects.all()
        serializer = PlantSerializer(plants, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = PlantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    elif request.method == 'DELETE':
        plant_id = request.data.get('id')
        try:
            plant = Plants.objects.get(id=plant_id)
            plant.delete()
            return Response(status=204)
        except Plants.DoesNotExist:
            return Response({'error': 'Plant not found'}, status=404)
