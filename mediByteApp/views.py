from turtle import home
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from mediByteApp.serializers import *

from .forms import *

from .models import *

# Create your views here.
class LoginView(View):
   def get(self,request):
        return render(request, 'administration/login.html')
   def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj=LoginModel.objects.get(username=username, password=password)
            request.session['user_id'] =obj.id
            if obj.usertype == 'admin':

                return HttpResponse('''<script>alert("Login successful");window.location='/homeView'</script>''')
            

            elif obj.usertype == 'Doctor':
                return HttpResponse('''<script>alert("Login successful");window.location='/drhome'</script>''')
            
            
            else:
                return HttpResponse('''<script>alert("Login unsuccessful");window.location='/'</script>''')
        except LoginModel.DoesNotExist:
            return HttpResponse('''<script>alert("Invalid credentials");window.location='/'</script>''')


    
class uploadView(View):
    def get(self,request):
        return render(request, 'administration/upload.html')
    
    
class usermanageView(View):
    def get(self,request):
        c=patientModel.objects.all()
        return render(request, 'administration/usermanage.html',{'user':c})    
    
class viewcomplaintsendreplyView(View):
    def get(self,request):
        c = complaintModel.objects.all()
        return render(request, 'administration/viewcomplaintsendreply.html', {'complaint':c})
class Reply(View):
    def post(self,request):
        c=complaintModel.objects.get(id=id)
        d=ReplyForm(request.POST,instance=c)
        if d.is_valid():
            d.save()
            return redirect('/viewcomplaintsendreply')   
    
class viewfeedbackView(View):
    def get(self,request):
        c = feedbackModel.objects.all()
        return render(request, 'administration/viewfeedback.html',{'feedback':c})
    
    

class managepatientrequestView(View):
    def get(self,request):
        c=bookingModel.objects.all()
        return render(request, 'doctor/managepatientrequest.html',{'booking':c}) 

class registerView(View):
    def get(self,request):
        c = doctorModel.objects.all()
        return render(request, 'doctor/register.html',{'doc':c})   

    def post(self,request):
        d=doctorForm(request.POST)
        if d.is_valid():
            reg = d.save(commit=False)
            doctor = LoginModel.objects.create(username=reg.Email,password=request.POST['password'],usertype='doctor')
            reg.LOGINID=doctor
            reg.save()
            return redirect('/')   
       
      

class vediocallView(View):
    def get(self,request):
        c = patientModel.objects.all()
        return render(request,'doctor/vediocall.html',{'c':c})        
        
    def post(self,request):
        c=doctorModel.objects.get(LOGINID__id=request.session['user_id'])
        d=meetForm(request.POST)
        if d.is_valid():
            reg = d.save(commit=False)
            reg.DOCTORID=c
            reg.save()
            return redirect('doctor/vediocall.html')   

class homeView(View):
    def get(self,request):
        return render(request, 'administration/home.html')        
        

class edituploadView(View):
    def get(self,request):
        return render(request, 'administration/editupload.html')        
        

class viewuploadView(View):
    def get(self,request):
        return render(request, 'administration/viewupload.html')        
        
class edituserView(View):
    def get(self,request):
        return render(request, 'administration/edituser.html')        
        

class editviewcomplaintView(View):
    def get(self,request):
        return render(request, 'administration/editviewcomplaint.html') 

class drhomeView(View):
    def get(self,request):
        return render(request, 'doctor/dr.home.html')
    
class approveuser(View):
    def get(self,request,id):
        c=patientModel.objects.get(id=id)
        c.LOGINID.usertype = "doctor"
        c.LOGINID.save()  
        return redirect('/usermanageView')


class declineuser(View):
    def get(self,request,id):
        c=patientModel.objects.get(id=id)
        c.LOGINID.usertype = "decline"
        c.LOGINID.save()  
        return redirect('/usermanageView')
    
class acceptuser(View):
    def get(self,request,id):
        c=bookingModel.objects.get(id=id)
        c.Status = "accept"
        c.save()
        return redirect('/managepatientrequest')


class Rejectuser(View):
    def get(self,request,id):
        c=bookingModel.objects.get(id=id)
        c.Status= "decline"
        c.save()  
        return redirect('/managepatientrequest')
    
class bookingView(View):
    def get(self,request):
        c=bookingModel.objects.all()
        return render(request, 'doctor/managepatientrequest.html',{'booking':c})        
        
    
    
    
#////////////////////////////////////////////////API//////////////////////////////////////////////////////


from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.status import(
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED)

class LoginPage(APIView):
    def post(self, request):
        print("##########")
        Response_dict = {}

        # Get data from the request
        username = request.data.get("username")
        password = request.data.get("password")
        print("$$$$$$$$$$$",username)
        # Validate input
        if not username or not password:
            Response_dict["message"] ="failed"
            return Response(Response_dict, status=HTTP_400_BAD_REQUEST)
        
        # Fetch the user from LoginTable
        t_user = LoginModel.objects.filter(username=username).first()
        print("%%%%%%%%%%%%%%%%%%",t_user)

        if not t_user:
            Response_dict["message"] = "failed"
            return Response(Response_dict,status=HTTP_401_UNAUTHORIZED)
        
        else:
            Response_dict["message"] ="success"
            Response_dict["login_id"] =t_user.id

            return Response(Response_dict, status=HTTP_200_OK)
        
class UserReg_api(APIView):
    def post(self, request):
        #print the request data for debugging ( can be removed later)
         print ("###################", request.data)

         #Initialize serializers for both user and login models
         user_serial = patientserializer(data=request.data)
         login_serial = Loginserializer(data=request.data)


        # Validate both serializers
         data_valid = user_serial.is_valid()
         login_valid = login_serial.is_valid()

        # if both are valid, save the date
         if data_valid and login_valid:
             login_profile = login_serial.save(usertype='USER')

             # Assign the login profile to the UserTable and save the UserTable
             user_serial.save(LOGINID=login_profile)

             # Return the serialized user date in the response
             return Response(user_serial.data, status=status.HTTP_201_CREATED)
         
         return Response({
             'login_error':login_serial.errors if not login_valid else None,
             'user_error': user_serial.errors if not data_valid else None
         },status=status.HTTP_400_BAD_REQUEST) 
    


class ViewDoctorApi(APIView):
    def get (self,request):
        obj = doctorModel.objects.all()
        Serializer = doctorserializer(obj, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)     
    
     
class ViewReplyApi(APIView):
    def get (self,request,lid):
        obj = complaintModel.objects.filter(PATIENTID__LOGINID__id = lid)
        Serializer = complaintserializer(obj, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)   

class feedbackApi(APIView):
    def post(self,request,id):
        c =patientModel.objects.get(LOGINID__id = id)
        d =feedbackserializer(data=request.data)
        if d.is_valid():
            d.save(PATIENTID=c)
            return Response(d.data,status=status.HTTP_200_OK) 
        
class resultApi(APIView):
    def post(self,request,id):
        c =patientModel.objects.get(LOGINID__id = id)
        d =resultserializer(data=request.data)
        if d.is_valid():
            d.save(USERID=c)
            return Response(d.data,status=status.HTTP_200_OK)  

class complaintApi(APIView):
  def get(self,request,id):
      c=complaintModel.objects.filter(PATIENTID__LOGINID__id=id)
      d=complaintserializer(c,many=True)
      print('-------------------', d.data)
      return Response(d.data, status=HTTP_200_OK)
  def post(self,request,id):
      d=patientModel.objects.get(LOGINID__id=id)
      c=complaintserializer(data=request.data)
      if c.is_valid():
          c.save(PATIENTID=d)
          return Response(c.data, status=status.HTTP_201_CREATED)
      return Response(c.errors, status=status.HTTP_400_BAD_REQUEST)
  
class AppointmentApi(APIView):
    def get (self,request):
        c = doctorModel.objects.all()
        Serializer =Appointmentserializer (c, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)  
    
class BookingAPI(APIView):
    def post(self,request,id):
        c =patientModel.objects.get(LOGINID__id = id)
        d =bookingserializer(data=request.data)
        if d.is_valid():
            d.save(USERID=c)
            return Response(d.data,status=status.HTTP_200_OK) 
    
    



        

        
class ViewVedioApi(APIView):
    def get (self,request,id):
        obj = meetModel.objects.filter(DOCTORID__id=id)
        Serializer = meetserializer(obj, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)  
    

class ManagepatientreqApi(APIView):
    def get (self,request,id):
        a = bookingModel.objects.filter(USERID__LOGINID__id=id)
        Serializer = bookinghisoryserializer(a, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)  
     
class FeedbackApi(APIView):
    def post(self,request,id):
        d=patientModel.objects.get(LOGINID__id = id)
        c=feedbackserializer(data=request.data)
        if c.is_valid():
            c.save(PATIENTID=d)
            return Response(c.data, status=status.HTTP_201_CREATED)
        return Response(c.errors, status=status.HTTP_400_BAD_REQUEST)






import google.generativeai as genai

genai.configure(api_key="AIzaSyAbc3iG3DDCIaxdPT2K-6ixJWP64YETRKU")

class uploadApi(APIView):
    def post(self, request, lid):
        # Extract blood test parameters from request data
        fasting_blood_sugar = request.data.get('Fasting_Blood_Sugar')
        post_prandial_blood_sugar = request.data.get('Post_Prandial_Blood_Sugar')
        fasting_lipid_profile = request.data.get('Fasting_Lipid_Profile')
        s_total_cholesterol = request.data.get('S_Total_Cholesterol')
        s_triglycerides = request.data.get('S_Triglycerides')
        hdl_cholesterol = request.data.get('HDL_Cholesterol')
        ldl_cholesterol = request.data.get('LDL_Cholesterol')
        vldl_cholesterol = request.data.get('VLDL_Cholesterol')
        blood_urea = request.data.get('Blood_Urea')
        s_creatinine = request.data.get('S_Creatinine')
        s_uric_acid = request.data.get('S_Uric_Acid')
        bun = request.data.get('Blood_Urea_Nitrogen')
        tsh = request.data.get('TSH')

        # Construct prompt for Gemini
        prompt = (
            "Analyze the following blood test results and predict potential diseases or health conditions:\n"
            f"Fasting Blood Sugar: {fasting_blood_sugar}\n"
            f"Post Prandial Blood Sugar: {post_prandial_blood_sugar}\n"
            f"Fasting Lipid Profile: {fasting_lipid_profile}\n"
            f"S. Total Cholesterol: {s_total_cholesterol}\n"
            f"S. Triglycerides: {s_triglycerides}\n"
            f"HDL Cholesterol: {hdl_cholesterol}\n"
            f"LDL Cholesterol: {ldl_cholesterol}\n"
            f"VLDL Cholesterol: {vldl_cholesterol}\n"
            f"Blood Urea: {blood_urea}\n"
            f"S. Creatinine: {s_creatinine}\n"
            f"S. Uric Acid: {s_uric_acid}\n"
            f"Blood Urea Nitrogen (BUN): {bun}\n"
            f"TSH (Thyroid Stimulating Hormone): {tsh}\n"
            "Provide a detailed analysis of potential diseases or conditions based on these values. and also remove content like It's critical to remember that I am an AI and this is NOT a substitute for professional medical advice. A doctor needs to review these results in the context of the patient's medical history, symptoms, and physical examination."
        )

        # Use Gemini to generate prediction
        model = genai.GenerativeModel('gemini-2.0-flash')
        # try:
        response = model.generate_content([prompt])
        print("Gemini response:--------", response.text)
        disclaimer = "It's critical to remember that I am an AI and this is NOT a substitute for professional medical advice. A doctor needs to review these results in the context of the patient's medical history, symptoms, and physical examination."
        cleaned_response = response.text.replace('*', '').replace(disclaimer, '').strip()
        print('=======================',cleaned_response)
        words = cleaned_response.split()
        if len(words) > 200:
            cleaned_response = ' '.join(words[:200])
            print("----------------------------------------")
            user_obj = patientModel.objects.get(LOGINID_id=lid)
            print("--------user_obj----------->", user_obj)
            obj = resultModel(
                USERID=user_obj,
                Result=cleaned_response,
                Fasting_Blood_Sugar=fasting_blood_sugar,
                Post_Prandial_Blood_Sugar=post_prandial_blood_sugar,
                Fasting_Lipid_Profile=fasting_lipid_profile,
                S_Total_Cholesterol=s_total_cholesterol,
                S_Triglycerides=s_triglycerides,
                HDL_Cholesterol=hdl_cholesterol,
                LDL_Cholesterol=ldl_cholesterol,
                VLDL_Cholesterol=vldl_cholesterol,
                Blood_Urea=blood_urea,
                S_Creatinine=s_creatinine,
                S_Uric_Acid=s_uric_acid,
                Blood_Urea_Nitrogen=bun,
                TSH=tsh
            )
            obj.save()
            

            print("--------obj----------->",user_obj)
        return Response({'prediction': cleaned_response})
        
        # except Exception as e:
        #     return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)     

    
     




        
        


