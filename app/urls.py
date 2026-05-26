from django.urls import path
from django.views.generic import TemplateView

from .views import GroupsView, MatchesView, NewsView, TopPlayersView

urlpatterns = [
    path('', TemplateView.as_view(template_name="index.html")),
    path("groups/", GroupsView.as_view()),
    path("matches/", MatchesView.as_view()),
    path("players/top/", TopPlayersView.as_view()),
    path("news/", NewsView.as_view()),
]
