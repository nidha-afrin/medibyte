from django.db import models

# Create your models here.
class LoginModel(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    usertype=models.CharField(max_length=100,null=True,blank=True)
 


class patientModel(models.Model):
    fullname=models.CharField(max_length=100,null=True,blank=True)
    Address=models.CharField(max_length=100,null=True,blank=True) 
    Email=models.CharField(max_length=100,null=True,blank=True) 
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    Age=models.CharField(max_length=100,null=True,blank=True) 
    gender=models.CharField(max_length=100,null=True,blank=True) 
    phone=models.IntegerField(null=True,blank=True) 
    LOGINID=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True)


class resultModel(models.Model):
    USERID = models.ForeignKey(patientModel,on_delete=models.CASCADE,null=True,blank=True)
    Fasting_Blood_Sugar=models.CharField(max_length=100,null=True,blank=True)
    Post_Prandial_Blood_Sugar=models.CharField(max_length=100,null=True,blank=True)
    Fasting_Lipid_Profile=models.CharField(max_length=100,null=True,blank=True)
    S_Total_Cholesterol=models.CharField(max_length=100,null=True,blank=True)
    S_Triglycerides=models.CharField(max_length=100,null=True,blank=True)
    HDL_Cholesterol=models.CharField(max_length=100,null=True,blank=True)
    LDL_Cholesterol=models.CharField(max_length=100,null=True,blank=True)
    VLDL_Cholesterol=models.CharField(max_length=100,null=True,blank=True)
    Blood_Urea=models.CharField(max_length=100,null=True,blank=True)
    S_Creatinine=models.CharField(max_length=100,null=True,blank=True)
    S_Uric_Acid=models.CharField(max_length=100,null=True,blank=True)
    Blood_Urea_Nitrogen=models.CharField(max_length=100,null=True,blank=True)
    TSH=models.CharField(max_length=100,null=True,blank=True)
    Result=models.TextField(null=True,blank=True)




class complaintModel(models.Model):
    complaint=models.CharField(max_length=100,null=True,blank=True)
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    reply=models.CharField(max_length=100,null=True,blank=True, default='pending')
    PATIENTID=models.ForeignKey(patientModel,on_delete=models.CASCADE,null=True,blank=True)

class feedbackModel(models.Model):  
    feedback=models.CharField(max_length=100,null=True,blank=True)
    rating=models.FloatField(max_length=100,null=True,blank=True)
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    PATIENTID=models.ForeignKey(patientModel,on_delete=models.CASCADE,null=True,blank=True)


class doctorModel(models.Model):
    fullname=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True) 
    Specialty=models.CharField(max_length=100,null=True,blank=True)
    Experience=models.CharField(max_length=100,null=True,blank=True)
    qualification=models.CharField(max_length=100,null=True,blank=True)
    Latitude=models.CharField(max_length=100,null=True,blank=True)
    Longitude=models.CharField(max_length=100,null=True,blank=True)
    Photo=models.FileField(null=True,blank=True)
    LOGINID=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True)

    
    



class meetModel(models.Model): 
    link=models.CharField(max_length=100,null=True,blank=True)
    DOCTORID=models.ForeignKey(doctorModel,on_delete=models.CASCADE,null=True,blank=True)
    PATIENTID=models.ForeignKey(patientModel,on_delete=models.CASCADE,null=True,blank=True)

class bookingModel(models.Model):
    USERID=models.ForeignKey(patientModel,on_delete=models.CASCADE,null=True,blank=True)
    DOCTORID=models.ForeignKey(doctorModel,on_delete=models.CASCADE,null=True,blank=True)
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    Status=models.CharField(max_length=100,null=True,blank=True)



    


