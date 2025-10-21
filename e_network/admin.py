from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from e_network.models import NetworkElement, Product


# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "model", "release_date")


@admin.register(NetworkElement)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "supplier_link", "debt", "created_at")
    list_filter = ("city",)
    actions = ["clear_debt"]

    def clear_debt(self, request, queryset):
        queryset.update(debt=0)

    clear_debt.short_description = "Очистить задолженность"

    def supplier_link(self, obj):
        if obj.supplier:
            opts = obj._meta
            url = reverse(
                "admin:%s_%s_change" % (opts.app_label, obj.supplier._meta.model_name), args=[obj.supplier.pk]
            )
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "Нет поставщика"

    supplier_link.short_description = "Поставщик"
