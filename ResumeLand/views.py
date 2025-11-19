from django.shortcuts import render, get_object_or_404
from .models import Resume

def resume_view(request, slug):
    resume = get_object_or_404(Resume, slug=slug)
    return render(request, 'resume.html', {'resume': resume})

def resume_list(request):
    resumes = Resume.objects.all()
    return render(request, 'resume_list.html', {'resumes': resumes})