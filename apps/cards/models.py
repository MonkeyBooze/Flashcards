from django.db import models

class Card(models.Model):
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:60]

class Deck(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    cards = models.ManyToManyField(Card, blank=True, related_name='decks')

    def __str__(self):
        return self.name 
    
    def card_count(self):
        return self.cards.count()
