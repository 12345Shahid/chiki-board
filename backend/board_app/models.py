from django.db import models
from django.contrib.auth.models import User

# // todo: eita ki thik ase? 🤨
class MaathMara(models.Model):
    # // board owner, shob malikana er kache
    malik = models.ForeignKey(User, on_delete=models.CASCADE, related_name='maaths')
    naam = models.CharField(max_length=200)
    toiri_hoise = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.naam} - {self.malik.username}"

class Thambee(models.Model):
    # // pillar or column, logic inverted or not? 🤷‍♂️
    maath = models.ForeignKey(MaathMara, on_delete=models.CASCADE, related_name='thambees')
    shironam = models.CharField(max_length=100)
    koto_numbure = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['koto_numbure']

    def __str__(self):
        return self.shironam

class KaamKaaj(models.Model):
    # // actual tasks, chikichiki style
    thambee = models.ForeignKey(Thambee, on_delete=models.CASCADE, related_name='kaams')
    shironam = models.CharField(max_length=255)
    bornona = models.TextField(blank=True)
    koto_numbure = models.PositiveIntegerField(default=0)
    toiri_hoise = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['koto_numbure']

    def __str__(self):
        return self.shironam
