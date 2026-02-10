from django.urls import path
from . import views

urlpatterns = [
  path("", views.board_view, name="board"),
  path("tasks/create/", views.create_task, name="task_create"),
  path("tasks/<int:task_id>/move/", views.move_task, name="task_move"),
  path("tasks/<int:task_id>/delete/", views.delete_task, name="task_delete"),
]