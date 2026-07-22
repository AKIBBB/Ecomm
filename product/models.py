from django.db import models

# Create your models here.
class Category(models.Model):
    title=models.CharField(unique=True, max_length=150)
    slug=models.SlugField(unique=True,max_length=150)
    featured=models.BooleanField(default=False)
    created_date=models.DateField(auto_now_add=True)
    class Meta:
        ordering=['title']

    def __str__(self) ->str:
        return self.title
    

class Product(models.Model):
    Category=models.ForeignKey(Category,related_name='products',on_delete=models.CASCADE)
    title=models.CharField(unique=True, max_length=150)
    slug=models.SlugField(unique=True,max_length=150)
    featured=models.BooleanField(default=False)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    thumbnail=models.URLField()
    description=models.TextField(null=True,blank=True,default='N/A')
    in_stock=models.BooleanField(default=True)
    created_date=models.DateTimeField(auto_now_add=True)
    updated_date=models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering=['-id']

    def __str__(self) -> str:
        return self.title
    
    @property
    def related(self):
        return self.Category.products.all().exclude(pk=self.pk)
    

class Slider(models.Model):
    title=models.CharField(max_length=50)
    banner= models.ImageField(upload_to='banners')
    show= models.BooleanField(default=True)
    created_date=models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.title