from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics

from apps.users.models import UserProfile
from apps.users.permissions import UserPermission, UserProfilePermission
from apps.users.serializers import UserSerializer, UserProfileSerializer


class UserProfileAPIView(APIView):
    serializer_class = UserSerializer
    permission_classes = [UserPermission]

    def get(self, request):
        user = request.user
        if not user.is_authenticated:
            return Response(
                data={'message': "user topilmadi"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        serializer = self.serializer_class(user)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            data=serializer.errors
        )

    def put(self, request):
        serializer = self.serializer_class(instance=request.user, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return Response(
            data=serializer.errors
        )

    def patch(self, request):
        serializer = self.serializer_class(instance=request.user, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return Response(
            data=serializer.errors
        )


class UserProfileDetailView(generics.RetrieveUpdateAPIView):
    permission_classes = [UserProfilePermission]
    serializer_class = UserProfileSerializer

    def get_object(self):
        return get_object_or_404(UserProfile, user=self.request.user)

    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)