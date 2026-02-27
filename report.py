from trytond.report import Report
from trytond.pool import Pool
import logging
from datetime import date

# print("=== REPORT.PY EST CHARGÉ ===")
class OpportunityReport(Report):
    __name__ = 'training.opportunity.report'

    @classmethod
    def get_context(cls, records, header, data):
        logger = logging.getLogger(__name__)
        
        logger.info("=" * 50)
        logger.info(f"Data: {data}")
        logger.info(f"Data keys: {list(data.keys()) if data else 'No data'}")
        logger.info(f"IDs: {data.get('ids') if data else 'No ids'}")
        
        context = super().get_context(records, header, data)
        
        # Itilize browse(data['ids']) tankou SAGE Edu
        if data and data.get('ids'):
            Opportunity = Pool().get('training.opportunity')
            opportunities = Opportunity.browse(data['ids'])
            context['opportunities'] = opportunities
            logger.info(f"Opportunities browsed: {len(opportunities)}")
        
        # Ajoute helpers
        context['get_state_label'] = cls.get_state_label
        context['format_date'] = cls.format_date
        context['create_date'] = date.today()
        
        logger.info(f"Context keys: {list(context.keys())}")
        logger.info("=" * 50)
        
        return context

    @classmethod
    def get_state_label(cls, state):
        labels = {
            'draft': 'Brouillon',
            'converted': 'Converti',
            'lost': 'Perdu',
        }
        return labels.get(state, state)

    @classmethod
    def format_date(cls, date):
        if date:
            return date.strftime('%d/%m/%Y')
        return ''
