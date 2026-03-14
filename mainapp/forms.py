from django import forms
from .models import Student, Staff, CustomUser, Department

class CustomUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password', 'user_type']

        def __init__(self,*args,**kwargs):
         super().__init__(*args,**kwargs)
         self.fields['username'].help_text = None

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['user', 'department', 'phone', 'image']

    def __init__(self, *args, **kwargs):
        super(StudentForm, self).__init__(*args, **kwargs)
        self.fields['user'].queryset = CustomUser.objects.filter(user_type='student')

class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['user', 'department', 'qualification']