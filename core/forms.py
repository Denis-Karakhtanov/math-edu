from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Report, Course, Student, Test, CustomUser 

class ContactForm(forms.Form):
    name = forms.CharField(max_length=120, label="Имя", widget=forms.TextInput(attrs={"class":"form-control"}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={"class":"form-control"}))
    subject = forms.CharField(max_length=200, label="Тема", widget=forms.TextInput(attrs={"class":"form-control"}))
    message = forms.CharField(label="Сообщение", widget=forms.Textarea(attrs={"class":"form-control", "rows":6}))

    # можно добавить валидацию, captcha и т.д.


class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['format', 'course']  # Только существующие поля
        widgets = {
            'format': forms.Select(attrs={'class': 'form-control'}),
            'course_id': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Обновите queryset для соответствия полям модели
        self.fields['course_id'].queryset = Course.objects.all()

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    role = forms.ChoiceField(
        choices=CustomUser.ROLE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    department = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'role', 'phone', 'department', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем классы Bootstrap ко всем полям
        for field_name in self.fields:
            if field_name not in ['role']:  # role уже имеет класс
                self.fields[field_name].widget.attrs['class'] = 'form-control'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.role = self.cleaned_data['role']
        user.phone = self.cleaned_data['phone']
        user.department = self.cleaned_data['department']
        
        if commit:
            user.save()
        return user
    