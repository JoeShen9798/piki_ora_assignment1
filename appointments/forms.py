from django import forms
from django.contrib.auth.models import User
from .models import Doctor, Appointment, AppointmentSlot

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['slot']

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'specialty', 'description']

class SlotForm(forms.ModelForm):
    class Meta:
        model = AppointmentSlot
        fields = ['doctor', 'date', 'start_time', 'end_time', 'is_booked']