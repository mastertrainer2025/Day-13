from django.contrib import admin

from moviesapp.models import Employee, Moviedata, User

# Register your models here.

admin.site.register(Moviedata)
admin.site.register(Employee)
admin.site.register(User)