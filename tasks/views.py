from .models import Task
from django.http import HttpResponse
from django .shortcuts import redirect, render
# Create your views here.
def index(request):
    all_data = Task.objects.all()
    context = {
        "all_data":all_data,
    }
    
    # return HttpResponse(all_data)
    return render(request, "tasks/index.html", context)

def add_task(request):
    context = {}
    if request.method == "GET":
        template_path = "tasks/add_task.html"
        return render(request, template_path, context)

    elif request.method == "POST":
        # print(request.POST)
        
        
        title = request.POST.get("title")
        completed = request.POST.get("completed") == "on"
        Task.objects.create(title=title, completed=completed)
        response = redirect("/tasks")
        return response
def edit_task(request):
    
    id = request.GET.get("id")
    task = Task.objects.get(id=id)
    return HttpResponse(task)