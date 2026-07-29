from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import AthleteProfile, Consent, User

@admin.register(User)
class AtlasUserAdmin(UserAdmin):
    model = User
    ordering = ("email",)
    list_display = ("email", "is_staff", "is_active")
    fieldsets = ((None, {"fields": ("email", "password")}), ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}), ("Important dates", {"fields": ("last_login", "date_joined")}))
    add_fieldsets = ((None, {"classes": ("wide",), "fields": ("email", "password1", "password2")} ),)

admin.site.register(AthleteProfile)
admin.site.register(Consent)

