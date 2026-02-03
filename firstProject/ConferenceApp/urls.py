from django.urls import path
from .views import (
    home, about, profile, conferenceList, ConferenceListView, ConferenceDetailView, ConfereceDeleteView, ConferenceCreateView, ConferenceUpdateView,
)

urlpatterns = [
    path('home/', home, name='conference-home'),
    path('about/', about, name='conference-about'),
    path('profile/<str:username>/', profile, name='conference-profile'),
    path('list/', conferenceList, name='conference-list'),
    path('list-view/', ConferenceListView.as_view(), name='conference-list-view'),
    path('detail/<int:pk>/', ConferenceDetailView.as_view(), name='conference-detail'),
    path('delete/<int:pk>/', ConfereceDeleteView.as_view(), name='conference-delete'),
    path('create/', ConferenceCreateView.as_view(), name='conference-create'),
    path('update/<int:pk>/', ConferenceUpdateView.as_view(), name='conference-update'),
]
