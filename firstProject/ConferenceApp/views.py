from django.http import HttpResponse
from django.shortcuts import render
from .forms import ConferenceForm
from .models import Conference
from django.views.generic import ListView , DetailView , DeleteView, CreateView , UpdateView 
from django.urls import reverse, reverse_lazy



# Create your views here.
def home(request):
    return HttpResponse("<h1>Welcome to the Conference App Home Page!</h1>")

#page HTML ==> def get_template
#json reponse ==> API

def about(request):
    name="Conference App"
    return render(request, 'conference/about.html', {'app_name': name})

#context ==> dictionnaire ==> key : HTML  variable name : variable to display

def profile(request, username):
    return render(request, 'conference/profile.html', {'username': username})

def conferenceList(request):
    list  = Conference.objects.all().order_by('-start_date') #Select * from Conferences
    return render(request, 'conference/conference_list.html', {'conferences': list})


class ConferenceListView(ListView):
    model = Conference
    template_name = 'conference/conference_list.html'
    context_object_name = 'conferences' 


class ConferenceDetailView(DetailView):
    model = Conference
    template_name = 'conference/conference_detail.html'
    context_object_name = 'conference'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)  


class ConfereceDeleteView(DeleteView):
    model = Conference
    template_name = 'conference/conference_delete.html'
    success_url = reverse_lazy('conference-list')


class ConferenceCreateView(CreateView):
    model = Conference
    form_class = ConferenceForm
    template_name = 'conference/conference_form.html'
    succcess_url = reverse_lazy ('conference-list')

class ConferenceUpdateView(UpdateView):
    model = Conference
    form_class = ConferenceForm
    template_name = 'conference/conference_form.html'
    success_message = "Conférence modifiée avec succès ✅"
    success_url = reverse_lazy('conference-list')



