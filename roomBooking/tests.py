import datetime as dt
from django.test import TestCase, override_settings
from django.core.management import call_command
from roomBooking.models import Booking

class Flow(TestCase):
    def test_flow(self):
        call_command('seed_rooms', verbosity=0)
        c=self.client; room='/Book_Room/1/orion/'; ax={'HTTP_X_REQUESTED_WITH':'XMLHttpRequest'}
        self.assertContains(c.get('/'),'href="/login/"')
        self.assertRedirects(c.get(room),'/login/',fetch_redirect_response=False)
        for u in ('/login/','/signup/','/media/roomImages/image1.jpg'): self.assertEqual(c.get(u).status_code,200,u)
        r=c.post('/signup/',{'username':'asha','email':'a@x.com','password1':'Str0ng!pass9','password2':'Str0ng!pass9'})
        self.assertRedirects(r,'/')
        for u in ('/',room,'/my_booking/','/Calendar_View/','/my_booking/?ajax=1'): self.assertEqual(c.get(u).status_code,200,u)
        d=(dt.date.today()+dt.timedelta(2)).isoformat()
        post=lambda s,e,day=d: c.post(room,{'booking_date':day,'start_time':s,'end_time':e},**ax).status_code
        self.assertEqual(post('23:00','00:00'),200)
        self.assertEqual(post('23:30','00:00'),409)   # midnight double booking
        self.assertEqual(post('10:00','11:00'),200)
        self.assertEqual(post('10:30','11:30'),409)
        self.assertEqual(post('11:00','12:00'),200)
        self.assertEqual(post('bad','12:00'),400)
        self.assertEqual(post('10:00','11:00','nope'),400)
        b=Booking.objects.first()
        self.assertEqual(c.get(f'{room}?modify_id={b.id}').status_code,200)
        self.assertEqual(c.get(f'{room}?modify_id=abc').status_code,200)
        self.assertEqual(c.post('/my_booking/',{'id':b.id},**ax).status_code,200)
        self.assertRedirects(c.get('/logout/'),'/')
        self.assertEqual(c.get('/my_booking/?ajax=1',**ax).status_code,401)
        self.assertRedirects(c.post('/login/',{'username':'asha','password':'Str0ng!pass9'}),'/')
