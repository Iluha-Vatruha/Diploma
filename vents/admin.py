from django.contrib import admin

from vents.models import Vent, List, Status, Order, Role, Profile, Characteristic, VentCharacteristics, ListItem, ListItemCharacteristics, OrderItem, OrderItemCharacteristics

# Register your models here.

@admin.register(Vent)
class VentAdmin(admin.ModelAdmin):
    list_display = ['title', 'picture']

@admin.register(Characteristic)
class CharacteristicAdmin(admin.ModelAdmin):
    list_display = ['title']

@admin.register(VentCharacteristics)
class VentCharacteristicsAdmin(admin.ModelAdmin):
    list_display = ['vent', 'characteristic']

@admin.register(List)
class ListAdmin(admin.ModelAdmin):
    list_display = ['user']

@admin.register(ListItem)
class ListItemAdmin(admin.ModelAdmin):
    list_display = ['list', 'vent', 'quantity']

@admin.register(ListItemCharacteristics)
class ListItemCharacteristicsAdmin(admin.ModelAdmin):
    list_display = ['listItem', 'characteristic', 'value']

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ['title', 'level']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['status', 'user', 'doc', 'task', 'comment', 'payment_receipt', 'created_at']

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'vent', 'quantity']

@admin.register(OrderItemCharacteristics)
class OrderItemCharacteristicsAdmin(admin.ModelAdmin):
    list_display = ['orderItem', 'characteristic', 'value']

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['level', 'title']

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'phone_number']