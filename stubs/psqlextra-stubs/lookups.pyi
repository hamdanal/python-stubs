from _typeshed import Incomplete

from django.db.models import lookups
from django.db.models.fields import related_lookups

class InValuesLookupMixin:
    def as_sql(self, compiler: Incomplete, connection: Incomplete) -> tuple[str, tuple[str | int, ...]]: ...

class InValuesLookup(InValuesLookupMixin, lookups.In): ...
class InValuesRelatedLookup(InValuesLookupMixin, related_lookups.RelatedIn): ...
