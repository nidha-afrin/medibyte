from rest_framework.serializers import *

from rest_framework import serializers

from .models import *



class Loginserializer(ModelSerializer):
    class Meta:
        model=LoginModel
        fields = '__all__' 
 

class patientserializer(ModelSerializer):
    class Meta:
        model=patientModel
        fields = '__all__' 

class complaintserializer(ModelSerializer):
    class Meta:
        model=complaintModel
        fields = '__all__' 


class feedbackserializer(ModelSerializer):
    class Meta:
        model=feedbackModel
        fields = '__all__' 
         
class doctorserializer(ModelSerializer):
    class Meta:
        model=doctorModel
        fields = '__all__' 

class meetserializer(ModelSerializer):
    class Meta:
        model=meetModel
        fields = '__all__' 
                 

class resultserializer(ModelSerializer):
    class Meta:
        model=resultModel
        fields = '__all__' 
                                  

class bookingserializer(ModelSerializer):
    
    class Meta:
        model=bookingModel
        fields = '__all__' 

class bookinghisoryserializer(ModelSerializer):
    fullname=serializers.CharField(source='DOCTORID.fullname')
    Specialty=serializers.CharField(source='DOCTORID.Specialty')
    Photo=serializers.FileField(source='DOCTORID.Photo')


    class Meta:
        model=bookingModel
        fields = ['Status','fullname','Specialty','Photo','date']         


class Replyserializer(ModelSerializer):
    class Meta:
        model=complaintModel
        fields = '__all__' 

class Appointmentserializer(ModelSerializer):
    class Meta:
        model=doctorModel
        fields = '__all__'         
                                  
         
 
 
    


    
