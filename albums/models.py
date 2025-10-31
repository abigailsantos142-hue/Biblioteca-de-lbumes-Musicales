# albums/models.py

from django.db import models 

class Album(models.Model): 
    GENEROS = [
        ('ROCK', 'Rock'),
        ('POP', 'Pop'),
        ('JAZZ', 'Jazz'),
        ('HIPHOP', 'Hip Hop'),
        ('OTRO', 'Otro'),
    ]
    
    titulo = models.CharField(max_length=200)
    artista = models.CharField(max_length=200)
    año_lanzamiento = models.IntegerField(null=True, blank=True)
    genero = models.CharField(max_length=50, choices=GENEROS, default='OTRO')

    def __str__(self):
        
        return f"{self.titulo} - {self.artista}"

# Create your models here.
