from django.shortcuts import render
from projectss.models import Project

def project_index(request):
    project = Project.objects.all()
    context = {
        "projects": project 
    }

    return render(request,"projectss/project_index.html",context)


def project_detail(request,pk):
    project = Project.objects.get(pk=pk)
    context = {
        'project':project
    }
    return render(request,"projectss/project_details.html",context)