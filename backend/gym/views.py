from django.views.decorators.csrf import csrf_exempt

import json

from django.http import JsonResponse
from .models import Bookings, GymClass, Member


# Get all gym classes
def gym_classes(request):
    classes = list(GymClass.objects.values())
    return JsonResponse({"classes": classes})


def class_list(request):
    classes = list(GymClass.objects.values())
    return JsonResponse({"classes": classes})


# Get classes with available spots
def open_class_list(request):
    classes = list(GymClass.objects.filter(spots__gt=0).values())
    return JsonResponse({"classes": classes})


# Get all members
def member_list(request):
    members = list(Member.objects.values())
    return JsonResponse({"members": members})


# Get all bookings
def bookings_list(request):
    bookings = list(Bookings.objects.values())
    return JsonResponse({"bookings": bookings})


@csrf_exempt
def book_class(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Use POST"}, status=405)

    data = json.loads(request.body)

    try:
        member = Member.objects.get(id=data["member_id"])
        gym_class = GymClass.objects.get(id=data["class_id"])

    except (Member.DoesNotExist, GymClass.DoesNotExist):
        return JsonResponse(
            {"error": "Member or class not found"},
            status=404
        )


    if gym_class.spots == 0:
        return JsonResponse(
            {"error": "This class is full"},
            status=400
        )
    Bookings.objects.create(member=member, gym_class=gym_class)
    gym_class.spots -= 1
    gym_class.save()

    return JsonResponse({"message": "Booked", "spots_left": gym_class.spots}, status=201)