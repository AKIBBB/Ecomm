from django.db import models

# Create your models here.
class Cupon(models.Model):
    code=models.CharField(unique=True, max_length=50)
    discount= models.PositiveBigIntegerField(help_text='discount in percentage')
    active=models.BooleanField(default=True)
    active_date=models.DateField()
    expiry_date=models.DateField()
    created_date=models.DateTimeField(auto_now_add=True)

    def __str__(self)->str:
        return self.code