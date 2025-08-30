from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, BlogPost
from .forms import ProjectForm

def home(request):
    # Fetch all projects to display them on the home page
    projects = Project.objects.all()
    return render(request, 'portfolio_app/home.html', {'projects': projects})

def project_list(request):
    projects = Project.objects.all()
    return render(request, 'portfolio_app/project_list.html', {'projects': projects})

def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'portfolio_app/home.html', {'form': form, 'projects': Project.objects.all()})

def blog_list(request):
    posts = BlogPost.objects.all()
    return render(request, 'portfolio_app/home.html', {'posts': posts})

def blog_detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'portfolio_app/blog_detail.html', {'post': post})
