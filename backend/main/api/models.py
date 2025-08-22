from django.db import models

# Create your models here.
# class Team(models.Model):
#     team_id    = models.IntegerField(primary_key=True)
#     team_name  = models.CharField(max_length=50, null=False)
#     team_city  = models.CharField(max_length=50, null=False)
#     conference = models.CharField(null=False, choices=("EAST", "WEST"))
    

# class Player(models.Model):
#     player_id  = models.IntegerField(primary_key=True)
#     team       = models.ForeignKey(
#                     Team, 
#                     on_delete=models.SET_NULL, 
#                     related_name='roster'
#                 )
#     first_name = models.CharField(max_length=50, null=False)
#     last_name  = models.CharField(max_length=50, null=False)


# class Coach(models.Model):
