from django.contrib import admin
from .models import Bookings, GymClass, Member

# Register your models here.
admin.site.register(GymClass)
admin.site.register(Member)
admin.site.register(Bookings)