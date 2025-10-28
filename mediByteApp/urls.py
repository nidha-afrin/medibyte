
from django.contrib import admin
from django.urls import include, path

from mediByteApp.views import *

urlpatterns = [
path('',LoginView.as_view(),name='login'),
path('uploadView',uploadView.as_view(),name='uploadView'),  
path('usermanageView',usermanageView.as_view(),name='usermanageView'),
path('viewcomplaintsendreplyView',viewcomplaintsendreplyView.as_view(),name='viewcomplaintsendreplyView'),
path('viewfeedbackView',viewfeedbackView.as_view(),name='viewfeedbackView'),
path('managepatientrequest',managepatientrequestView.as_view(),name='managepatientrequest'),
path('registerView',registerView.as_view(),name='registerView'),
path('vediocallView',vediocallView.as_view(),name='vediocallView'),
path('homeView',homeView.as_view(),name='homeView'),
path('edituploadView',edituploadView.as_view(),name='edituploadView'),
path('viewuploadView',viewuploadView.as_view(),name='viewuploadView'),
path('editviewcomplaintView',editviewcomplaintView.as_view(),name='editviewcomplaintView'),
path('reply/<int:id>',Reply.as_view(),name='reply'),
path('drhome',drhomeView.as_view(),name='drhome'),
path('approveuser/<int:id>',approveuser.as_view(),name='approveuser'),
path('declineuser/<int:id>',declineuser.as_view(),name='declineuser'),
path('acceptuser/<int:id>',acceptuser.as_view(),name='acceptuser'),
path('Rejectuser/<int:id>',Rejectuser.as_view(),name='Rejectuser'),






path('LoginPage/',LoginPage.as_view()),
path('UserReg_api/',UserReg_api.as_view()),
path('ViewDoctorApi/',ViewDoctorApi.as_view()),
path('ViewReplyApi/',ViewReplyApi.as_view()),
path('feedbackApi/',feedbackApi.as_view()),
path('resultApi/<int:id>',resultApi.as_view()),
path('uploadApi/<int:lid>', uploadApi.as_view(), name='uploadApi'),
path('FeedbackApi/<int:id>',FeedbackApi.as_view()),
path('complaintApi/<int:id>',complaintApi.as_view()),
path('AppointmentApi/',AppointmentApi.as_view()),
path('ManagepatientreqApi/<int:id>',ManagepatientreqApi.as_view()),
path('vediocallApi/<int:id>',ViewVedioApi.as_view()),
path('BookingAPI/<int:id>',BookingAPI.as_view()),










    

]