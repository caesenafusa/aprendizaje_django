from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=50)
    documento = models.IntegerField()
    fecha_nac=models.DateField()
    foto=models.ImageField(upload_to='usuarios/fotos')

    def __str__(self):
        return f'{self.nombre} {self.documento}'