from collections.abc import Iterable, Sequence
from typing import Any, Generic, Literal, Self, overload
from typing_extensions import TypeVar

from django.db import models
from django.db.models import Expression, Model, Q
from django.db.models.constraints import BaseConstraint
from django.db.models.indexes import Index

from psqlextra.sql import PostgresQuery
from psqlextra.types import ConflictAction

type ConflictTarget = Sequence[str | tuple[str, ...]] | BaseConstraint | Index

_ModelT_co = TypeVar("_ModelT_co", covariant=True, bound=Model)
_RowT_co = TypeVar("_RowT_co", covariant=True, default=_ModelT_co)  # ONLY use together with _ModelT_co
_TargetT = TypeVar("_TargetT", bound=ConflictTarget | None, default=None)
_ActionT = TypeVar("_ActionT", bound=ConflictAction | None, default=None)

class PostgresQuerySet(models.QuerySet[_ModelT_co, _RowT_co], Generic[_ModelT_co, _RowT_co, _TargetT, _ActionT]):
    query: PostgresQuery
    conflict_target: _TargetT
    conflict_action: _ActionT
    conflict_update_condition: Expression | Q | str | None
    index_predicate: Expression | Q | str | None
    update_values: dict[str, Any]
    def annotate(self, **annotations: Any) -> Self: ...  # type: ignore[override] # missing `*args`
    def rename_annotations(self, **annotations: str) -> Self: ...
    # Calling on_conflict on a queryset without a conflict target or action fills in the
    # conflict target and action for the queryset (cf. first overload).
    @overload
    def on_conflict[M: Model, R](
        self: PostgresQuerySet[M, R, None, None],
        fields: ConflictTarget,
        action: ConflictAction,
        index_predicate: Expression | Q | str | None = None,
        update_condition: Expression | Q | str | None = None,
        update_values: dict[str, Any | Expression] | None = None,
    ) -> PostgresQuerySet[M, R, ConflictTarget, ConflictAction]: ...
    @overload
    def on_conflict(
        self,
        fields: ConflictTarget,
        action: ConflictAction,
        index_predicate: Expression | Q | str | None = None,
        update_condition: Expression | Q | str | None = None,
        update_values: dict[str, Any | Expression] | None = None,
    ) -> Self: ...
    # Whether bulk_insert returns models or dictionaries depends on:
    # - If the queryset does not have a conflict target or action, it always returns models.
    # - If the queryset has a conflict target or action, it returns models if return_model is
    #   True, and dictionaries if return_model is False.
    @overload
    def bulk_insert[M: Model](
        self: PostgresQuerySet[M, Any, None, None],
        rows: Iterable[dict[str, Any]],
        return_model: bool = False,
        using: str | None = None,
    ) -> list[M]: ...
    @overload
    def bulk_insert[M: Model](
        self: PostgresQuerySet[M, Any, ConflictTarget, ConflictAction],
        rows: Iterable[dict[str, Any]],
        return_model: Literal[True],
        using: str | None = None,
    ) -> list[M]: ...
    @overload
    def bulk_insert[M: Model](
        self: PostgresQuerySet[M, Any, ConflictTarget, ConflictAction],
        rows: Iterable[dict[str, Any]],
        return_model: Literal[False] = False,
        using: str | None = None,
    ) -> list[dict[str, Any]]: ...
    @overload
    def bulk_insert[M: Model](
        self: PostgresQuerySet[M, Any, ConflictTarget, ConflictAction],
        rows: Iterable[dict[str, Any]],
        return_model: bool = False,
        using: str | None = None,
    ) -> list[M] | list[dict[str, Any]]: ...
    def insert(self, using: str | None = None, **fields: Any) -> Any: ...
    def insert_and_get(self, using: str | None = None, **fields) -> _ModelT_co: ...
    def upsert(
        self,
        conflict_target: ConflictTarget,
        fields: dict[str, Any],
        *,
        index_predicate: Expression | Q | str | None = None,
        using: str | None = None,
        update_condition: Expression | Q | str | None = None,
    ) -> int | None: ...
    def upsert_and_get(
        self,
        conflict_target: ConflictTarget,
        fields: dict[str, Any],
        *,
        index_predicate: Expression | Q | str | None = None,
        using: str | None = None,
        update_condition: Expression | Q | str | None = None,
    ) -> _ModelT_co | None: ...
    @overload
    def bulk_upsert(
        self,
        conflict_target: ConflictTarget,
        rows: Iterable[dict[str, Any]],
        index_predicate: Expression | Q | str | None = None,
        *,
        return_model: Literal[True],
        using: str | None = None,
        update_condition: Expression | Q | str | None = None,
    ) -> list[_ModelT_co]: ...
    @overload
    def bulk_upsert(
        self,
        conflict_target: ConflictTarget,
        rows: Iterable[dict[str, Any]],
        index_predicate: Expression | Q | str | None = None,
        return_model: Literal[False] = False,
        using: str | None = None,
        update_condition: Expression | Q | str | None = None,
    ) -> list[dict[str, Any]]: ...
    @overload
    def bulk_upsert(
        self,
        conflict_target: ConflictTarget,
        rows: Iterable[dict[str, Any]],
        index_predicate: Expression | Q | str | None = None,
        return_model: bool = False,
        using: str | None = None,
        update_condition: Expression | Q | str | None = None,
    ) -> list[_ModelT_co] | list[dict[str, Any]]: ...
