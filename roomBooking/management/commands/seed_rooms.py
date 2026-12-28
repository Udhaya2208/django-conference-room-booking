from django.core.management.base import BaseCommand
from roomBooking.models import RoomsAvailable


class Command(BaseCommand):
    help = "Add sample rooms if the database has none."

    def handle(self, *args, **options):
        if RoomsAvailable.objects.exists():
            self.stdout.write("Rooms already exist, nothing added.")
            return
        rooms = [("Orion", 4), ("Vega", 6), ("Atlas", 8), ("Nova", 12)]
        for i, (name, capacity) in enumerate(rooms, 1):
            RoomsAvailable.objects.create(
                roomId=i, roomName=name, roomCapacity=capacity,
                roomImages=f"roomImages/image{i}.jpg", roomMonitor=True,
                whiteBoard=i % 2 == 1, videoConferencing=capacity >= 6)
        self.stdout.write(self.style.SUCCESS("4 sample rooms added."))
