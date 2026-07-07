from django.contrib import admin
from .models import Order, OrderItem, SondageConfig, ReponseSondage


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone", "total_price", "status", "created_at")
    list_filter = ("status", "created_at")
    list_editable = ("status",)  # 🔥 modification directe dans la liste
    search_fields = ("full_name", "phone")


admin.site.register(OrderItem)
admin.site.register(SondageConfig)
admin.site.register(ReponseSondage)