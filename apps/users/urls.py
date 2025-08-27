from django.urls import path

from apps.users.views import UserProfileAPIView, UserProfileDetailView

app_name = 'users'

urlpatterns = [
    path('', UserProfileAPIView.as_view(), name='profile'),
    path('profile/', UserProfileDetailView.as_view(), name='user_profile')
]
