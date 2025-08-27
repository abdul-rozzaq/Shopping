from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "service_name", "client", "worker", "price", "status", "specializations_list")
    list_filter = ("status", "specializations", "worker")
    search_fields = ("service_name", "client__username", "client__email")
    # raw_id_fields = ("client", "worker")
    filter_horizontal = ("specializations",)
    ordering = ("-id",)

    def specializations_list(self, obj):
        return ", ".join(s.name for s in obj.specializations.all())

    specializations_list.short_description = "Specializations"
