import json

# from django.views.decorators.csrf import csrf_exempt
# from django.shortcuts import render
from django.http import JsonResponse
from .models import Bookings, GymClass, Member

# Create your views here.
def gym_classes(request):
    classes = list(GymClass.objects.values())
    return JsonResponse({"classes": classes})

def class_list(request):
    classes = list(GymClass.objects.values())
    return JsonResponse({"classes": classes})

def open_class_list(request):
    classes = list(GymClass.objects.filter(spots__gt=0).values())
    return JsonResponse({"classes": classes})

def member_list(request):
    members = list(Member.objects.values())
    return JsonResponse({"members": members})

def bookings_list(request):
    bookings = list(Bookings.objects.values())
    return JsonResponse({"bookings": bookings})

def book_class(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Use POST"}, status=405)
    data = json.loads(request.body)


 
