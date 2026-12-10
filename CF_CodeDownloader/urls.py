from django.contrib import admin
from django.urls import include, path
from . import views

urlpatterns = [
   path('',views.Signin,name='signin'),
   path('Fetchdata/',views.FetchForm,name='FetchData'),
   path('DownloadCOde/',views.Downloadcode,name="problemDetails"),
   path('Login/',views.Login,name="login"),
   path('logindata/',views.LoginData,name="logindata"),
   path('CodeDownloadAsPDF',views.CodeAsPDF,name='pdf'),
   path('CodeDownloadAsFILE',views.CodeAsFILE,name='file'),
   path('UpdatePDFCount/',views.PDFCount,name='pdfcnt'),
   path('UpdateFILECount/',views.FILECount,name='filecnt'),
   path('gateNotes/<str:submissionId>/',views.GateNote,name='notes'),
   path('collectNotes/',views.CollectNotes,name='collectnote')

]