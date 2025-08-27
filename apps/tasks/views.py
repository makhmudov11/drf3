from datetime import date

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.tasks.models import Task
from apps.tasks.permissions import IsAdminOrOwner
from apps.tasks.serializers import TaskSerializer


# Create your views here.
class TaskAPIView(APIView):
    permission_classes = [IsAdminOrOwner]
    serializer_class = TaskSerializer

    def get(self, request, pk=None):
        if pk:
            tasks = Task.objects.get(pk=pk, user=request.user)
            serializer = self.serializer_class(tasks)
            return Response(
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        tasks = Task.objects.filter(
            user=request.user,
            status='medium',
            priority='high',
            due_date__lt=date.today()
        )
        if not tasks.exists():
            return Response(
                {"message": "Mos keladigan task topilmadi"},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = self.serializer_class(tasks, many=True)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(
            data=serializer.data,
            status=status.HTTP_201_CREATED
        )

    def update_task(self, request, pk, partial=False):
        task = get_object_or_404(Task, pk=pk, user=request.user)
        serializer = self.serializer_class(instance=task, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            data=serializer.data,
            status=status.HTTP_202_ACCEPTED
        )

    def put(self, request, pk):
        return self.update_task(request=request, pk=pk)

    def patch(self, request, pk):
        return self.update_task(request=request, pk=pk, partial=True)

    def delete(self, request, pk):
        task = get_object_or_404(Task, pk=pk, user=request.user)
        task.delete()
        return Response(
            data={"message": "Task o'chirildi"},
            status=status.HTTP_200_OK
        )
