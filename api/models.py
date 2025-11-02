from django.db import models

# Create your models here.
class Product(models.Model):
    product_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    description=models.CharField(max_length=255)
    price=models.DecimalField( max_digits=15, decimal_places=2)
    stock=models.PositiveIntegerField()

    class Meta:
        db_table='products'
    
    def __str__(self):
        return self.name