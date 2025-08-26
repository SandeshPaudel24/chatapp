from django.urls import path, include


urlpatterns = [
    path("chatroom/", include("chatroom.urls")),
]