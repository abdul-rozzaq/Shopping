from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User
from .models.specialization import Specialization


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("id", "first_name", "last_name", "username", "email", "role", "gender", "is_active")
    list_filter = ("role", "gender", "is_active", "is_staff")

    list_editable = ["role", "gender"]

    search_fields = ("username", "email", "specializations")

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_("Personal Info"), {"fields": ("first_name", "last_name", "email")}),
        (_("Role Info"), {"fields": ("role", "specializations", "gender")}),
        (_("Permissions"), {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        (_("Important dates"), {"fields": ("last_login",)}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "password1", "password2", "role", "specializations", "gender", "is_active", "is_staff"),
            },
        ),
    )

    ordering = ("username",)

    def get_role_display(self, obj):
        return obj.get_role_display()

    get_role_display.short_description = _("Role")

    def get_gender_display(self, obj):
        return obj.get_gender_display()

    get_gender_display.short_description = _("Gender")


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
