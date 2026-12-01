from django.db import models
from teacher.models import Teacher

# Create your models here.
class Notes(models.Model):
    notes_id = models.AutoField(primary_key=True)
    # teacher_id = models.IntegerField()
    teacher=models.ForeignKey(Teacher,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    note = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'notes'

