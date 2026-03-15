import random
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import ListView, DetailView, TemplateView
from django.views.decorators.http import require_POST
from .models import Deck, Card


def _session_key(deck_id):
    return f"deck{deck_id}_progress"


def _init_session(request, deck):
    """Tasuje karty i zapisuje kolejkę w sesji."""
    key = _session_key(deck.pk)
    cards_pks = list(deck.cards.values_list('pk', flat=True))
    random.shuffle(cards_pks)
    request.session[key] = {
        "known": [],
        "repeat": [],
        "queue": cards_pks,
    }
    return request.session[key]


class DeckListView(ListView):
    model = Deck
    template_name = "cards/deck_list.html"
    context_object_name = "decks"


class DeckDetailView(DetailView):
    model = Deck
    template_name = "cards/deck_detail.html"
    context_object_name = "deck"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['cards'] = self.object.cards.all()
        return ctx


class StudyView(TemplateView):
    template_name = 'cards/study.html'

    def get(self, request, pk):
        deck = get_object_or_404(Deck, pk=pk)
        key = _session_key(pk)
        progress = request.session.get(key)

        if not progress:
            progress = _init_session(request, deck)

        if not progress['queue']:
            return redirect(reverse('cards:study_summary', kwargs={'pk': pk}))

        card = get_object_or_404(Card, pk=progress['queue'][0])
        total = len(progress['known']) + len(progress['repeat']) + len(progress['queue'])
        done = len(progress['known']) + len(progress['repeat'])

        return self.render_to_response({
            'deck': deck,
            'card': card,
            'done': done,
            'total': total,
            'card_number': done + 1,
        })


@require_POST
def study_result(request, pk):
    deck = get_object_or_404(Deck, pk=pk)
    key = _session_key(pk)
    progress = request.session.get(key)

    if not progress or not progress['queue']:
        return redirect(reverse('cards:study', kwargs={'pk': pk}))

    card_pk = progress['queue'].pop(0)
    result = request.POST.get('result')

    if result == 'known':
        progress['known'].append(card_pk)
    else:
        progress['repeat'].append(card_pk)

    request.session[key] = progress
    request.session.modified = True

    if not progress['queue']:
        return redirect(reverse('cards:study_summary', kwargs={'pk': pk}))

    return redirect(reverse('cards:study', kwargs={'pk': pk}))


@require_POST
def reset_progress(request, pk):
    get_object_or_404(Deck, pk=pk)
    key = _session_key(pk)
    if key in request.session:
        del request.session[key]
    messages.success(request, "Postęp został zresetowany.")
    return redirect(reverse('cards:study', kwargs={'pk': pk}))


def study_summary(request, pk):
    deck = get_object_or_404(Deck, pk=pk)
    key = _session_key(pk)
    progress = request.session.get(key)

    if not progress:
        return redirect(reverse('cards:study', kwargs={'pk': pk}))

    known_count = len(progress['known'])
    repeat_count = len(progress['repeat'])
    total = known_count + repeat_count

    return render(request, 'cards/summary.html', {
        'deck': deck,
        'known_count': known_count,
        'repeat_count': repeat_count,
        'total': total,
    })