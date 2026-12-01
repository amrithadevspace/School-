from django.db import models

# Create your models here.
class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=45)
    fist_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)
    email_id = models.CharField(max_length=45)
    phone_no = models.CharField(max_length=45)
    qualification = models.CharField(max_length=200)
    subject = models.CharField(max_length=45)
    user_name = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'teacher'


