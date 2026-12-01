from django.db import models
from student.models import Student
# Create your models here.
class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    date = models.DateField()
    complaint = models.CharField(max_length=200)
    reply = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'complaint'

