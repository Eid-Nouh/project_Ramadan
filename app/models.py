from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=50)
    logo = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


class Group(models.Model):
    name = models.CharField(max_length=5)

    def __str__(self):
        return f"Group {self.name}"


class GroupStanding(models.Model):
    group = models.ForeignKey(Group, related_name="standings", on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    played = models.PositiveIntegerField(default=0)
    won = models.PositiveIntegerField(default=0)
    drawn = models.PositiveIntegerField(default=0)
    lost = models.PositiveIntegerField(default=0)

    goals_for = models.PositiveIntegerField(default=0)
    goals_against = models.PositiveIntegerField(default=0)
    points = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("group", "team")
        ordering = ["-points", "-goals_for"]

    def __str__(self):
        return f"{self.team} - {self.group}"


class Match(models.Model):
    STAGES = [
        ("group", "Group"),
        ("round16", "Round of 16"),
        ("quarter", "Quarter"),
        ("semi", "Semi"),
        ("final", "Final"),
    ]

    home_team = models.ForeignKey(Team, related_name="home", on_delete=models.CASCADE)
    away_team = models.ForeignKey(Team, related_name="away", on_delete=models.CASCADE)

    home_score = models.IntegerField(null=True, blank=True)
    away_score = models.IntegerField(null=True, blank=True)

    date = models.DateField()
    time = models.TimeField()

    stage = models.CharField(max_length=10, choices=STAGES)
    group = models.ForeignKey(Group, null=True, blank=True, on_delete=models.SET_NULL)

    played = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team}"


class Player(models.Model):
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    goals = models.PositiveIntegerField(default=0)
    assists = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateField()
    important = models.BooleanField(default=False)

    def __str__(self):
        return self.title
