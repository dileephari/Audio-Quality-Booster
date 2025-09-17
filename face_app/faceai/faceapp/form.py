from django import forms
from .models import AudioFile
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class AudioUploadForm(forms.ModelForm):
    EFFECT_CHOICES = [
        ('normal', 'Normal'),
        ('fast', 'Fast'),
        ('slow', 'Slow'),
        ('robot', 'Robot'),
        ('deep', 'Deep'),
        ('highpitch', 'High Pitch'),
    ]

    NOISE_CHOICES = [
        ('none', 'No Noise Reduction'),
        ('light', 'Light Noise Reduction'),
        ('full', 'Full Noise Reduction'),
    ]

    effect = forms.ChoiceField(choices=EFFECT_CHOICES, required=True)
    noise = forms.ChoiceField(choices=NOISE_CHOICES, required=True, label="Noise Reduction Level")

    class Meta:
        model = AudioFile
        fields = ['title', 'file', 'effect', 'noise']


class CustomUserForm(UserCreationForm):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter User Name'}))
    email=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Email Address'}))
    password1=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Password'}))
    password2=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Confirm Password'}))
    class Meta:
        model=User
        fields=['username','email','password1','password2']
