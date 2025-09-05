from django.shortcuts import render, redirect
from django.contrib import messages
from .models import HeroSection,About,Project,Skill,Gallery

from django.core.mail import send_mail
from .forms import ContactForm
from django.conf import settings

def home(request):
    hero = HeroSection.objects.first()
    featured_projects = Project.objects.order_by('-date_created')[:3] 
    skills_section = Skill.objects.all()[:6]   # ✅ only 6 skills
    about = About.objects.first()
    images = Gallery.objects.all().order_by('-created_at')

    return render(request, "index.html", {
        "hero": hero,
        "featured_projects": featured_projects,
        "skills_section": skills_section,
        "about": about,
        "images": images,
    })



def about(request):

    about = About.objects.first()
    return render(request,'about.html', {"about":about})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully! 🎉")
            return redirect('contact')  # redirect back to contact page
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})
def projects(request):
    # projects = Project.objects.all()
    # return render(request,'projects.html',{"projects":projects})

    projects = Project.objects.all().order_by('-date_created')
    return render(request, "projects.html", {"projects": projects})

def skills(request):
    skills = Skill.objects.all()
    return render(request,'skills.html',{'skills': skills})

def gallery(request):
    images = Gallery.objects.all().order_by('-created_at')
    return render(request,'gallery.html',{'images':images})