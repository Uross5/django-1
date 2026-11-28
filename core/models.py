from django.db import models

# class Product is a product table in db

class Categories(models.Model):
    name=models.CharField(max_length=64,unique=True)


    class Meta:
        db_table = 'categories'

    def __str__(self):
        return self.name

class Product(models.Model):
    title=models.CharField(max_length=200) #title varchar(200)
    price=models.DecimalField(max_digits=10,decimal_places=2) #price decimal(10)
    description=models.TextField(blank=True) # description TEXT, nullable
    category=models.ForeignKey(Categories,on_delete=models.CASCADE, null=True)

    class Meta:
        db_table = 'product'



