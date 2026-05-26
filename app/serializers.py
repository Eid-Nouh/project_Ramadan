from rest_framework import serializers

from .models import Group, GroupStanding, Match, News, Player, Team


class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = "__all__"


class GroupStandingSerializer(serializers.ModelSerializer):
    team = TeamSerializer()

    class Meta:
        model = GroupStanding
        fields = "__all__"


class GroupSerializer(serializers.ModelSerializer):
    standings = GroupStandingSerializer(many=True)

    class Meta:
        model = Group
        fields = ["id", "name", "standings"]


class MatchSerializer(serializers.ModelSerializer):
    home_team = TeamSerializer()
    away_team = TeamSerializer()

    class Meta:
        model = Match
        fields = "__all__"


class PlayerSerializer(serializers.ModelSerializer):
    team = TeamSerializer()

    class Meta:
        model = Player
        fields = "__all__"


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = "__all__"
