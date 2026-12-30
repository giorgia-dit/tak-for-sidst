from django.conf import settings
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.utils import timezone
from django.views.generic import CreateView, DetailView, ListView, TemplateView

from .models import Card, Story, Touch
from .viewmixins import TableDataContextMixin, GameOnMixin

__all__ = [
    'CardDetailView',
    'CardListView',
    'CardTouchView',
    'HelpView',
    'StoryCreateView',
]


class CardListView(GameOnMixin, TableDataContextMixin, ListView):
    model = Card
    template_name = 'table/cards.html'


class CardDetailView(DetailView):
    model = Card
    slug_field = 'seat'
    slug_url_kwarg = 'seat'
    template_name = 'modals/card.html'


class CardTouchView(GameOnMixin, TableDataContextMixin, DetailView):
    model = Card
    slug_field = 'token'
    slug_url_kwarg = 'token'
    template_name = 'table/card.html'

    def get_table_data(self):
        data = super().get_table_data()
        data['card_name'] = self.object.name
        data['card_seat'] = self.object.seat
        data['card_previous_seen_at'] = self.object.last_seen_at
        return data

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        previous_seen_at = context['table_data']['card_previous_seen_at']
        context['show_intro'] = (
            previous_seen_at is None
            or Touch.objects.filter(touched_at__gt=previous_seen_at).exists()
        )
        context['card_story'] = Story.objects.filter(card=self.object).first()
        if context['table_game_over']:
            context['show_intro'] = context['card_story'] is None
        return context

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.touch()
        context = self.get_context_data(object=self.object)
        self.object.update_last_seen()
        return self.render_to_response(context)


class HelpView(TemplateView):
    template_name = 'modals/help.html'


class StoryCreateView(CreateView):
    model = Story
    fields = ['before', 'after']
    http_method_names = ['post']

    def dispatch(self, request, *args, **kwargs):
        self.card = get_object_or_404(Card, token=kwargs['token'])
        if timezone.localdate() < settings.GAME_END or Story.objects.filter(card=self.card).exists():
            return redirect('table:card_touch', token=self.card.token)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.card = self.card
        return super().form_valid(form)

    def form_invalid(self, form):
        return redirect('table:card_touch', token=self.card.token)

    def get_success_url(self):
        return reverse('table:card_touch', kwargs={'token': self.card.token})
