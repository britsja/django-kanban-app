from django.http import HttpResponseBadRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST
from .models import Task

def board_view(request):
  tasks = Task.objects.all().order_by("-created_at")
  columns = {
    "planning": tasks.filter(status=Task.Status.PLANNING).order_by("created_at"),
    "progress": tasks.filter(status=Task.Status.PROGRESS).order_by("created_at"),
    "completed": tasks.filter(status=Task.Status.COMPLETED).order_by("created_at"),
  }
  return render(request, "board/board.html", {"colums": columns})

@require_POST
def create_task(request):
  title = (request.POST.get("title") or "").strip()
  if not title:
    return HttpResponseBadRequest("Title required")
  
  task = Task.objects.create(title=title)
  return render(request, "board/partials/task_card.html", {"task": task})

@require_POST
def move_task(request, task_id: int):
  task = get_object_or_404(Task, id=task_id)
  new_status = request.POST.get("status")

  valid = {Task.Status.PLANNING, Task.Status.PROGRESS, Task.Status.COMPLETED}
  if new_status not in valid:
    return HttpResponseBadRequest("Invalid Status")
  
  task.status = new_status
  task.save(update_fields=["status"])

  return render(request, "board/partials/task_card.html", {"task": task})

@require_POST
def delete_task(request, task_id: int):
  task = get_object_or_404(Task, id=task_id)
  task.delete()
  return HttpResponse("")