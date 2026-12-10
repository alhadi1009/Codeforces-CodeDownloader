from django.contrib import admin
from .models import UserInformation,SubmissionInformation,NoteInformation

# Register your models here.
class UserInformationAdmin(admin.ModelAdmin):
    list_display=('handle','apiKey','apiSecret')
admin.site.register(UserInformation,UserInformationAdmin)  

class SubmissionInformationAdmin(admin.ModelAdmin):
    list_display = ('Id', 'userConfirm', 'CountPDF', 'CountFile')
admin.site.register(SubmissionInformation,SubmissionInformationAdmin)  

class NoteInformationAdmin(admin.ModelAdmin):
    list_display=('Notes','subId','Date',)
admin.site.register(NoteInformation,NoteInformationAdmin)  





