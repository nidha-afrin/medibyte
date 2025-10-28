from django.forms import ModelForm
from mediByteApp.models import *

class patientForm(ModelForm):
    class Meta:
        model = patientModel
        fields = ['fullname','Address','Email','gender','phone']

class complaintForm(ModelForm):
    class Meta:
        model = complaintModel
        fields = ['complaint','reply']

class ReplyForm(ModelForm):
    class Meta:
        model = complaintModel
        fields = ['reply']


class feedbackForm(ModelForm):
    class Meta:
        model = feedbackModel
        fields = ['feedback','rating']

class doctorForm(ModelForm):
    class Meta:
        model =doctorModel
        fields =['fullname','Email','Specialty','Experience','qualification','Latitude','Longitude','Photo']        


class meetForm(ModelForm):
    class Meta:
        model =meetModel
        fields =['link','PATIENTID']        

class bookingForm(ModelForm):
    class Meta:
        model =bookingModel
        fields =['USERID','DOCTORID','Status']        





