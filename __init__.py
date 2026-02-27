from trytond.pool import Pool
from . import opportunity
from . import party
from . import report

def register():
    Pool.register(
        opportunity.Opportunity,
        opportunity.ConvertStart,
        party.Party,
        opportunity.OpportunityMonthly,
        module='opportunity', type_='model'
    )
    Pool.register(
        opportunity.Convert,
        module='opportunity', type_='wizard'
    )
    Pool.register(
        report.OpportunityReport,  # ← CHANGÉ ICI
        module='opportunity', type_='report'
    )
