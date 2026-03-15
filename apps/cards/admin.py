from django.contrib import admin
from .models import Card, Deck


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ['question', 'created_at']
    search_fields = ['question', 'answer']
    list_filter = ['created_at']
    readonly_fields = ['created_at']


@admin.register(Deck)
class DeckAdmin(admin.ModelAdmin):
    list_display = ['name', 'card_count', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']
    filter_horizontal = ['cards']
    readonly_fields = ['created_at']

    @admin.display(description='Liczba kart')
    def card_count(self, obj):
        return obj.cards.count()