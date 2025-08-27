from django.urls import path

from apps.tasks.views import TaskAPIView

app_name = 'tasks'

urlpatterns = [
    path('', TaskAPIView.as_view(), name='list'),
    path('<int:pk>/', TaskAPIView.as_view(), name='task-detail'),
]
