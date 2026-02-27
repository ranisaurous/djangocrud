from django import forms
from . models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['firstname', 'lastname', 'age','course']
        widgets = {
            'firstname': forms.TextInput(attrs={'class':'form-control', 'placeholder':'First Name'}),
            'lastname': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Last Name'}),
            'age': forms.NumberInput(attrs={'class':'form-control'}),
            'course': forms.Select(choices=[
                ('MIT','MIT'),
                ('Cybersecurity','Cybersecurity'),
                ('Data science','Data science'),
                ('Artificial Intelligence','Artificial Intelligence'),
            ],
            attrs={'class':'form-control', 'placeholder':'Select your course'}),
        }