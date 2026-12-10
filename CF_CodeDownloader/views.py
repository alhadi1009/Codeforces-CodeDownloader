import base64
import hashlib
import json
import secrets
import time
from django.contrib import messages
from django.core import serializers
from django.core.paginator import Paginator

from django.views.decorators.csrf import csrf_exempt
from django.db.models import BigIntegerField
from django.db.models.functions import Cast
from django.db.models.fields import BigIntegerField
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from fpdf import FPDF
import requests

from .models import UserInformation,SubmissionInformation,NoteInformation



# Create your views here.

def Signin(request):
    return render(request,'CF_CodeDownloader/registration.html')
def FetchForm(request):
    if request.method == 'POST':
        handle = request.POST.get('handle', '').strip()
        apiKey = request.POST.get('apiKey', '').strip()
        apiSecret = request.POST.get('apiSecret', '').strip()
        saveCredentials = request.POST.get('saveCredentials')

        if not handle or not apiKey or not apiSecret:
            return HttpResponseRedirect(reverse('signin'))

        current_time = str(int(time.time()))
        rand = str(secrets.randbelow(900000) + 100000)

        params = {
            "apiKey": apiKey,
            "count": "1",
            "from":1,
            "handle": handle,
            "includeSources": "true",
            "time": current_time,
        }
        query = "&".join(f"{k}={v}" for k, v in sorted(params.items()))
        msg = f"{rand}/user.status?{query}#{apiSecret}"
        api_sig = rand + hashlib.sha512(msg.encode()).hexdigest()

        try:
            response = requests.get(
                "https://codeforces.com/api/user.status",
                params={**params, "apiSig": api_sig},
                timeout=15,
            )
            data = response.json()
        except requests.RequestException:
            return HttpResponseRedirect(reverse("signin"))

        if data.get("status") == "OK":
            try:
                response = requests.get(
    "https://codeforces.com/api/user.info",
    params={"handles": handle},
    timeout=15
)
                userInformation = response.json()
                print(UserInformation)
            except requests.RequestException:
                messages.error(request, "Handle May be Wrong!")

                return HttpResponseRedirect(reverse("signin"))
            try:
                response = requests.get(
    "https://codeforces.com/api/user.rating",
    params={"handle": handle},
    timeout=15
)
                userRating = response.json()

            except  requests.RequestException:
                messages.error(request, "Handle May be Wrong!")

                return HttpResponseRedirect(reverse("signin"))
            try :
                response = requests.get(
    f"https://codeforces-stats.tashif.codes/{handle}/stats",
    timeout=15
)
                Data = response.json()

                totalProblemCount = Data["data"]["totalSolved"]
            except  requests.RequestException:
                messages.error(request, "Handle May be Wrong!")
                return HttpResponseRedirect(reverse("signin"))

            
            if saveCredentials is None:
                return render(request,'CF_CodeDownloader/profile.html',{
                    'totalProblemCount':totalProblemCount,
                    'userInformation':userInformation,
                    'userRating':userRating,
                    'Handle':handle,
                    'ApiKey':apiKey,
                    'ApiSecret':apiSecret,
                    'save':'False',
                })                  
            else:
                # write here next extended from.
                print(saveCredentials)
                if  UserInformation.objects.filter(handle=handle).exists():
                    UserInformation.objects.filter(handle=handle).delete()
                UserInformation.objects.create(
                        handle=handle,
                        apiKey=apiKey,
                        apiSecret=apiSecret

                    )
                return render(request,'CF_CodeDownloader/profile.html',{
                                    'totalProblemCount':totalProblemCount,
                                    'userInformation':userInformation,
                                    'userRating':userRating,
                                    'Handle':handle,
                                    'ApiKey':apiKey,
                                    'ApiSecret':apiSecret,
                                    'save':'True',
                                })    


        else:
            print("API Error:", data.get("comment"))
            messages.error(request, "Credentials May be Wrong !")

            return HttpResponseRedirect(reverse("signin"))
    return HttpResponseRedirect(reverse('signin'))

def Downloadcode(request):
    handle = request.POST.get('Handle')
    apiKey =request.POST.get('apiKey')
    apiSecret =request.POST.get('apiSecret')
    save = request.POST.get('isSave')
    print(save)
    print("Handle:", repr(handle))
    print("API Key:", repr(apiKey))
    print("API Secret exists:", bool(apiSecret))
    page = request.GET.get('page')
    print(page)
    current_time = str(int(time.time()))
    rand = str(secrets.randbelow(900000) + 100000)

    params = {
        "apiKey": apiKey,
        "count": "100",
        "from":(int(page)-1)*100+1,
        "handle": handle,
        "includeSources": "true",
        "time": current_time,
        
    }
    query = "&".join(f"{k}={v}" for k, v in sorted(params.items()))
    msg = f"{rand}/user.status?{query}#{apiSecret}"
    api_sig = rand + hashlib.sha512(msg.encode()).hexdigest()
    try:
        response = requests.get(
            "https://codeforces.com/api/user.status",
            params={**params, "apiSig": api_sig},
            timeout=15,
        )
        data = response.json()
    except requests.RequestException:
        return HttpResponseRedirect(reverse("signin"))

    tempstore=[]
    localStore = {}
    for sub in data['result']:
        if sub['verdict']=='OK':

            unique = (
                sub['problem']['contestId'],
                sub['problem']['index']
            )
           
            if unique not in localStore:
                localStore[unique] = sub
                tempstore.append(sub['id'])
                print(sub['id'])
                if save == 'True' and not SubmissionInformation.objects.filter(Id=sub['id']).exists():
                    SubmissionInformation.objects.create(
            userConfirm=UserInformation.objects.get(handle=handle),
            Id=sub['id']
        )

                    SubmissionInformation.objects.filter(userConfirm=UserInformation.objects.get(handle=handle)).annotate(numeric_id=Cast('Id', BigIntegerField())).order_by('-numeric_id')
    if save=='True':                
        myData = list(
        SubmissionInformation.objects.filter(
            userConfirm=UserInformation.objects.get(handle=handle),
            Id__in=tempstore
        )
        
    )
        data_dict = {item.Id: item for item in myData}
        for key, problems in localStore.items():
            item = data_dict.get(str(problems['id']))
            problems['CountFile'] = item.CountFile if item else 0
            problems['CountPDF'] = item.CountPDF if item else 0

        

    return render(request,'CF_CodeDownloader/Problems.html',{
        'localStore':localStore,
        'page':page,
        'Handle':handle,
        'ApiKey':apiKey,
        'ApiSecret':apiSecret,
        'save':save,
        'myData':data,

    })
def Login(request):
    return render(request,'CF_CodeDownloader/login.html')
def LoginData(request):
    handle =request.POST.get('handle')
    if not UserInformation.objects.filter(handle =handle).exists():
        messages.error(request, "You should Registration !")

        return  HttpResponseRedirect(reverse('login'))
    Queryset = UserInformation.objects.get(handle=handle)
    try:
        response = requests.get(
        "https://codeforces.com/api/user.info",
        params={"handles": handle},
        timeout=15
    )
        userInformations = response.json()
        print(userInformations)
    except requests.RequestException:
        messages.error(request, "CF server Error!")
    
        return HttpResponseRedirect(reverse("'login'"))
    try:
        response = requests.get(
        "https://codeforces.com/api/user.rating",
        params={"handle": handle},
        timeout=15
    )
        userRating = response.json()
    
    except  requests.RequestException:
        messages.error(request, "CF server Error!")
    
        return HttpResponseRedirect(reverse("'login'"))
    try :
        response = requests.get(
        f"https://codeforces-stats.tashif.codes/{handle}/stats",
        timeout=15
    )
        Data = response.json()
    
        totalProblemCount = Data["data"]["totalSolved"]
    except  requests.RequestException:
        messages.error(request, "CF server Error!")
        return HttpResponseRedirect(reverse("login"))
    

    return render(request,'CF_CodeDownloader/profile.html',{
                                        'totalProblemCount':totalProblemCount,
                                        'userInformation':userInformations,
                                        'userRating':userRating,
                                        'Handle':handle,
                                        'ApiKey':Queryset.apiKey,
                                        'ApiSecret':Queryset.apiSecret,
                                        'save':'True',
                                    })





class CodePDF(FPDF):
    def add_header(self,name):
        self.set_font('helvetica',style="B",size=15)
        self.cell(50)
        self.cell(30, 10, name, align="C")
        self.ln(20)
    def add_footer(self):
        self.set_auto_page_break(auto=False)
        self.set_y(-15)
        self.set_font('helvetica', style='I', size=8)
        self.set_text_color(68, 68, 68)
        self.cell(0, 10, 'CF CodeDownloader', align='C')   
    def create(self,code,name):
        self.set_auto_page_break(auto=True, margin=20)

        self.add_page()

        self.add_header(name)

        self.set_font("Courier", size=10)
        self.multi_cell(0, 5, code)

        self.add_footer()
        self.output("test.pdf")
        print("hi hai ")

        return self.output()
def CodeAsPDF(request):
    try:
        data = json.loads(request.body)

        code = base64.b64decode(data['code']).decode('utf-8')
        name = data['name']

        pdf = CodePDF()
        pdf_data = pdf.create(code, name)
        print("PDF DATA:", pdf_data[:20])
        print("PDF SIZE:", len(pdf_data))

        response = HttpResponse(
        bytes(pdf_data),
        content_type='application/pdf'
    )
        print(response.content[:20])
        print(response.content[-20:])
        print(len(response.content))

        return response

    except Exception as e:
       return HttpResponseRedirect(reverse('problemDetails'))
    
    
def CodeAsFILE(request):
    data = json.loads(request.body)
    code = base64.b64decode(data['code'])
    name = data['name']
    language = data['language']

    extension = "txt"

    if "C++" in language:
        extension = "cpp"
    elif "Python" in language:
        extension = "py"
    elif "Java" in language:
        extension = "java"
    elif "C#" in language:
        extension = "cs"
    elif "JavaScript" in language:
        extension = "js"
    elif language.startswith("C"):
        extension = "c"
    print(language)
    print(extension)    

    response = HttpResponse(code, content_type='text/plain')
    response['X-File-Extension'] = extension


    return response 
@csrf_exempt
def PDFCount(request):
    data = json.loads(request.body)

    val = SubmissionInformation.objects.get(Id=data['id'])

    val.CountPDF += 1
    val.save()

    print(val.CountPDF)

    return JsonResponse({'success': True})
@csrf_exempt
def FILECount(request):
    data = json.loads(request.body)

    val = SubmissionInformation.objects.get(Id=data['id'])

    val.CountFile += 1
    val.save()


    return JsonResponse({'success': True})

def GateNote(request,submissionId):
    submission = SubmissionInformation.objects.get(Id=submissionId)

    note = submission.notes.all().order_by('-Date')
    data = serializers.serialize('json', note)

    return HttpResponse(data, content_type='application/json')

@csrf_exempt
def CollectNotes(request):
    data= json.loads(request.body)
    subId = SubmissionInformation.objects.get(Id=data['subId'])
    NoteInformation.objects.create(
       Notes=data['note'] ,
       subId=subId
    )

    
    return JsonResponse({'success': True})
