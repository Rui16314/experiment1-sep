
from otree.api import *
from .models import C, Subsession, Group, Player
import json

class ResultsDashboard(Page):
    @staticmethod
    def vars_for_template(player: Player):
        session = player.session
        seq = session.config.get('app_sequence', [])
        revenue = session.vars.get('revenue', {})
        labels, data = [], []
        for app in seq:
            if app == 'results_dashboard':
                continue
            if app in revenue and revenue[app]:
                labels.append(app)
                vals = revenue[app]
                data.append(sum(vals)/len(vals))
        return dict(labels_json=json.dumps(labels), data_json=json.dumps(data))

page_sequence = [ResultsDashboard]
