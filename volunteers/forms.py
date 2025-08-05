from django import forms
from .models import Volunteer

class VolunteerForm(forms.ModelForm):
    """
    Form for the volunteer registration page.
    """
    class Meta:
        model = Volunteer
        fields = ['name', 'email', 'phone', 'interests']
