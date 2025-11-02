from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=32)
    category_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category_name

    class Meta:
        verbose_name_plural = 'Категории'


class News(models.Model):
    new_name = models.CharField(max_length=64)
    new_des = models.TextField()
    new_image = models.ImageField(upload_to='news/')
    new_category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.new_name

    class Meta:
        verbose_name_plural = 'Новости'