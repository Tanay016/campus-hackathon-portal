from django.contrib import admin
from .models import Event, Team, Registration

admin.site.register([Event, Team, Registration])