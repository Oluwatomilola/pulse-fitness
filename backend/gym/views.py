import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login
from django.views.decorators.http import require_POST

from .models import Member, GymClass, Bookings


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
    if request.user.is_staff is False:
        return JsonResponse({"error": "Staff only"}, status=403)

    bookings = list(
        Bookings.objects.values("id", "member__name", "gym_class__name")
    )
    return JsonResponse({"bookings": bookings})


@csrf_exempt
def book_class(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Use POST"}, status=405)

    data = json.loads(request.body)

    try:
        member = Member.objects.get(email=request.user.email)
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


@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "Use POST"}, status=405)

    data = json.loads(request.body)
    user = authenticate(request, username=data["username"],     password=data["password"])
    if user is None:
        return JsonResponse({"error": "Wrong username or password"}, status=401)
    login(request, user)
    return JsonResponse({"message": "Logged in", "username": user.  username, "is_staff": user.is_staff})
