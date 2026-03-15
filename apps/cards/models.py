from django.db import models
from django.urls import reverse


class Card(models.Model):
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Karta'
        verbose_name_plural = 'Karty'

    def __str__(self):
        return self.question[:60]


class Deck(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    cards = models.ManyToManyField(Card, blank=True, related_name='decks')

    class Meta:
        ordering = ['name']
        verbose_name = 'Talia'
        verbose_name_plural = 'Talie'

    def __str__(self):
        return self.name

    @property
    def card_count(self):
        return self.cards.count()

    def get_absolute_url(self):
        return reverse('cards:deck_detail', kwargs={'pk': self.pk})
