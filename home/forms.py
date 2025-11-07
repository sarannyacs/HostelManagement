from django import forms
from .models import *

class prdct_form(forms.ModelForm):
    class Meta:
        model=Room_tbl
        fields=['rnum','desp','price','sharing','image']

class announ_form(forms.ModelForm):
    class Meta:
        model=Announ_tbl
        fields=['dates','title','des']

class Student_form(forms.ModelForm):
    class Meta:
        model=Student
        fields=['name','user','mobile','email','add','rumnum','amount']

class Complaint_form(forms.ModelForm):
    class Meta:
        model=Complaints
        fields=['date','complaints','images']