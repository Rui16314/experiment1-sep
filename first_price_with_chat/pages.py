
from otree.api import *
from .models import C, Subsession, Group, Player

class Introduction(Page):
    timeout_seconds = 0
    @staticmethod
    def vars_for_template(player: Player):
        return dict(bid_seconds=C.BID_SECONDS)

class Chat(Page):
    timeout_seconds = 0
    def is_displayed(player: Player):
        return True

class Bid(Page):
    timeout_seconds = C.BID_SECONDS
    form_model = 'player'
    form_fields = ['bid']

    @staticmethod
    def vars_for_template(player: Player):
        return dict(valuation=player.valuation)

    @staticmethod
    def error_message(player: Player, values):
        b = values.get('bid')
        if b is None:
            return 'Please enter a bid.'
        if b < cu(0) or b > cu(100):
            return 'Bid must be between 0 and 100.'

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        if timeout_happened:
            player.bid = cu(0)

class WaitForBids(WaitPage):
    after_all_players_arrive = 'set_payoffs'

class Results(Page):
    timeout_seconds = 0
    @staticmethod
    def vars_for_template(player: Player):
        return dict()

page_sequence = [Introduction, Chat, Bid, WaitForBids, Results]
