from django.contrib import admin

# Register your models here.
from .models import Employee,Role,Department

admin.site.register(Employee)
admin.site.register(Department)
admin.site.register(Role)
