from django.shortcuts import render
from .forms import ContactForm 
from django.middleware.csrf import get_token
from django.http import HttpResponseRedirect
from .models import ContactMessage


# Create your views here.
def home(request):
    return render(request, 'home.html')

def projects(request):
    return render(request, 'projects.html')
    
def about(request):
    return render(request, 'about.html')

def contact(request):
    form= ContactForm()
    csrf_token = get_token(request)
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message']
            )
            form.save()
            return HttpResponseRedirect('/contact/?sent=true')
    

    return render(request, 'contact.html', {'form':form, "csrf_token": csrf_token, 'request': request})
