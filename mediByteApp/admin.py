from django.contrib import admin

from mediByteApp.models import *

# Register your models here.
admin.site.register(LoginModel)
admin.site.register(patientModel)
admin.site.register(complaintModel)
admin.site.register(feedbackModel)
admin.site.register(doctorModel)
admin.site.register(meetModel)
admin.site.register(bookingModel)
admin.site.register(resultModel)

