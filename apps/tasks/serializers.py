from rest_framework import serializers

from apps.tasks.models import Task
from apps.users.serializers import UserProfileSerializer


class TaskSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'user', 'status', 'priority', 'created_at', 'due_date']
