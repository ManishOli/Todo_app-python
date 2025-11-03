from django.db import models

# Create your models here.

#if there is any changes in models.py ,then run 
#python manage.py makemigrations
#python manage.py migrate


class Todo(models.Model):
    title=models.CharField(max_length=200) #varchar,char

    def __str__(self):
        return self.title