from django.contrib import admin
from .models import Card, Deck

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ['question', 'created_at']
    search_fields = ['question', 'answer']

@admin.register(Deck)
class DeckAdmin(admin.ModelAdmin):
    list_display = ['name', 'card_count', 'created_at']
    filter_horizontal = ['cards']

    def card_count(self, obj):
        return obj.cards.count()
    card_count.short_description = 'Liczba kart'   