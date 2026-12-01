from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=45)
    student_name = models.CharField(max_length=45)
    addmission_no = models.CharField(max_length=45)
    date_of_birth = models.DateField()
    adress = models.CharField(max_length=45)
    guardian = models.CharField(max_length=45)
    phone_no = models.CharField(max_length=45)
    email_id = models.CharField(max_length=45)
    date_of_addmission = models.DateField()
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'student'


