from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'category', 'item_price', 'is_vegetarian', 'is_available', 'created_at')
    list_filter = ('category', 'is_vegetarian', 'is_available')
    search_fields = ('item_name', 'item_description')
    list_editable = ('item_price', 'is_available')
