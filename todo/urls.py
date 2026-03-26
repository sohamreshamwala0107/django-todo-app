from django.urls import path
from . import views

urlpatterns = [
    path('',views.index),
    path('update/<str:task_id>',views.update_task),
    path('delete/<str:task_id>',views.delete_task)
]