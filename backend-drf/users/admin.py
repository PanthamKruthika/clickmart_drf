from django.contrib import admin
from . models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class UserAdmin(BaseUserAdmin):
    list_display = ['email','first_name','last_name']
    fieldsets = ()

admin.site.register(User, UserAdmin)