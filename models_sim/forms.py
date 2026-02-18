from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone']
# fields = '__all__'
#  __all__  can be used to include all fields of the model in the form.
