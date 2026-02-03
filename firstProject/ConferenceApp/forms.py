from django import forms
from .models import Conference

class ConferenceForm(forms.ModelForm):
    start_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    class Meta:
        model = Conference
        #fields = ['name', 'location', 'theme', 'start_date', 'end_date']
        fields = '__all__'  # Include all fields from the Conference model&
        