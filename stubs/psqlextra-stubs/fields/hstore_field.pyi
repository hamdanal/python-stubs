from collections.abc import Mapping
from typing_extensions import TypeVar

from django.contrib.postgres.fields import HStoreField as DjangoHStoreField

_ST_HStore_contra = TypeVar("_ST_HStore_contra", contravariant=True, default=Mapping[str, str | None])
_GT_HStore_co = TypeVar("_GT_HStore_co", covariant=True, default=dict[str, str | None])

class HStoreField(DjangoHStoreField[_ST_HStore_contra, _GT_HStore_co]):
    uniqueness: list[str | tuple[str, ...]] | None
    required: list[str] | None
