from django.contrib import admin

from e_network.models import Product, NetworkElement


# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'model', 'release_date')

@admin.register(NetworkElement)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'supplier_link', 'debt', 'created_at')
    list_filter = ('city',)
    actions = ['clear_debt']

    def clear_debt(self, request, queryset):
        queryset.update(debt=0)

    clear_debt.short_description = 'Очистить задолженность'

    def supplier_link(self, obj):
        if obj.supplier:
            return f'<a href="/admin/network/networknode/{obj.supplier.pk}/change/">{obj.supplier.name}</a>'
        return 'Нет поставщика'

    supplier_link.short_description = 'Поставщик'
    supplier_link.allow_tags = True


