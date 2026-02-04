from django.urls import path
from .views import *
from django.views.generic import TemplateView
urlpatterns = [
    path('', TemplateView.as_view(template_name="index.html")),
    path("groups/", GroupsView.as_view()),
    path("matches/", MatchesView.as_view()),
    path("players/top/", TopPlayersView.as_view()),
    path("news/", NewsView.as_view()),
]
