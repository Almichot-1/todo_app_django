from django.contrib import admin
from .models import Task, Catagory, Priority

admin.site.register(Task)
admin.site.register(Catagory)
admin.site.register(Priority)
