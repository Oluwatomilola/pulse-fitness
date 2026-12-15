from django.shortcuts import render
from django.http import JsonResponse
from .models import GymClass

# Create your views here.
def gym_classes(request):
    classes = list(GymClass.objects.values())
    return JsonResponse({"classes": classes})