from django.db import models

# Create your models here.



class Trainer(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    
class Course(models.Model):
    
    name = models.CharField(max_length=100)

    duration = models.CharField(max_length=50)

    fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.PROTECT,
        related_name='courses'
    )

    def __str__(self):
        return self.name