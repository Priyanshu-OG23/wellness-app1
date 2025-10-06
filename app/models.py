# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings



class UserRole(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=[('doctor','Doctor'), ('user','User')], default='user')




class Department(models.Model):
    deptname = models.CharField(db_column='Deptname', unique=True, max_length=100, blank=True, null=True)  # Field name made lowercase.
    deptdescription = models.CharField(db_column='Deptdescription', max_length=180, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'department'


class Disease(models.Model):
    disease_id = models.AutoField(primary_key=True)
    disease_name = models.CharField(max_length=150)
    disease_description = models.TextField(blank=True, null=True)
    causes = models.TextField(blank=True, null=True)
    symptoms = models.TextField()
    what_to_eat = models.JSONField(db_column='what_to_Eat', blank=True, null=True)  # Field name made lowercase.
    what_to_avoid = models.JSONField(db_column='what_To_Avoid', blank=True, null=True)  # Field name made lowercase.
    indication = models.TextField(blank=True, null=True)
    contraindication = models.TextField(blank=True, null=True)
    dept = models.ForeignKey(Department, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'disease'

    def __str__(self):
        return self.disease_name 

