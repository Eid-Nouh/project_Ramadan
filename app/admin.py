from django.contrib import admin

from .models import Group, GroupStanding, Match, News, Player, Team

admin.site.register(Group)
admin.site.register(Team)
admin.site.register(GroupStanding)
admin.site.register(Match)
admin.site.register(Player)
admin.site.register(News)



