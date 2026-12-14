from django.contrib import admin
from .models import Order, OrderItem, Reservation

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('item_name', 'unit_price', 'quantity')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'email', 'phone')
    list_editable = ('status',)
    inlines = [OrderItemInline]

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'reservation_date', 'reservation_time', 'guests', 'phone', 'status')
    list_filter = ('status', 'reservation_date')
    search_fields = ('customer_name', 'email', 'phone')
    list_editable = ('status',)
