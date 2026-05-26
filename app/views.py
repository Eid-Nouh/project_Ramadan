from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Group, Match, News, Player
from .serializers import GroupSerializer, MatchSerializer, NewsSerializer, PlayerSerializer


class GroupsView(APIView):
    def get(self, request):
        groups = Group.objects.prefetch_related("standings__team")
        serializer = GroupSerializer(groups, many=True)
        return Response(serializer.data)


class MatchesView(APIView):
    def get(self, request):
        stage = request.GET.get("stage")
        if stage:
            matches = Match.objects.filter(stage=stage)
        else:
            matches = Match.objects.all()
        serializer = MatchSerializer(matches, many=True)
        return Response(serializer.data)


class TopPlayersView(APIView):
    def get(self, request):
        players = Player.objects.order_by("-goals")[:10]
        return Response(PlayerSerializer(players, many=True).data)


class NewsView(APIView):
    def get(self, request):
        news = News.objects.all()
        return Response(NewsSerializer(news, many=True).data)
