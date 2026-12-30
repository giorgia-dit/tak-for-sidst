from django.conf import settings
from django.db.models import F, Min
from django.utils import timezone

from .models import Card, Touch, Story


class GameOnMixin:
    """Show the placeholder page instead of the table before settings.GAME_START."""

    placeholder_template_name = 'table/placeholder.html'

    def get_template_names(self):
        if timezone.localdate() < settings.GAME_START:
            return [self.placeholder_template_name]
        return super().get_template_names()


class TableDataContextMixin:
    """Add to the context the data the table animation needs, as table_data."""

    def get_table_data(self):
        return {
            'cards': list(Card.objects.values('seat', 'snak', 'gejst', 'undren', 'minder')),
            'touches': list(Touch.objects.values(seat=F('card__seat'), at=F('touched_at'))),
            'game_over': timezone.localdate() >= settings.GAME_END
        }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cards = Card.objects.annotate(first_touched_at=Min('touches__touched_at'))
        context['table_cards'] = cards
        context['table_seated_count'] = cards.filter(first_touched_at__isnull=False).count()
        context['table_waiting_count'] = cards.count() - context['table_seated_count']
        context['table_days_left'] = (settings.GAME_END - timezone.localdate()).days
        context['table_data'] = self.get_table_data()

        context['table_game_over'] = timezone.localdate() >= settings.GAME_END
        if context['table_game_over']:
            context['table_stories'] = Story.objects.order_by('?')
        return context
