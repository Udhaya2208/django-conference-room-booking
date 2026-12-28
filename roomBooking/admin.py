from django.contrib import admin
from roomBooking.models import RoomsAvailable, Booking


@admin.register(RoomsAvailable)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('roomName', 'roomCapacity', 'is_maintenance')
    list_editable = ('is_maintenance',)
    list_filter = ('is_maintenance',)
    actions = ('start_maintenance', 'end_maintenance')

    @admin.action(description="Put selected rooms under maintenance")
    def start_maintenance(self, request, queryset):
        count = queryset.update(is_maintenance=True)
        self.message_user(request, f"{count} room(s) put under maintenance.")

    @admin.action(description="Make selected rooms available")
    def end_maintenance(self, request, queryset):
        count = queryset.update(is_maintenance=False)
        self.message_user(request, f"{count} room(s) available again.")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('bookedRoom', 'bookedDate', 'startTime', 'endTime', 'bookedByUsername')
    list_filter = ('bookedDate', 'bookedRoom')