from django.utils import timezone

from django.db import models

# Create your models here.
class UserInformation(models.Model):
    handle = models.CharField(max_length=24, primary_key=True)
    apiKey = models.CharField(max_length=100)
    apiSecret = models.CharField(max_length=100)

  

class SubmissionInformation(models.Model):
    userConfirm = models.ForeignKey(UserInformation,on_delete=models.CASCADE,related_name='whoUser') 
    Id = models.CharField(max_length=64, primary_key=True)  
    CountPDF = models.IntegerField(default=0)
    CountFile = models.IntegerField(default=0)  


class NoteInformation(models.Model):
    Notes = models.CharField(max_length=150)  
    subId= models.ForeignKey(SubmissionInformation,on_delete=models.CASCADE,related_name='notes')
    Date = models.DateTimeField(default=timezone.now)
    

