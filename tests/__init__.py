from __future__ import annotations

from collections.abc import Iterable
from types import GenericAlias, UnionType
from typing import Any, TypeAlias, TypeVar, Union, cast, get_args, get_origin

import numpy as np
from shapely.geometry.base import BaseMultipartGeometry, GeometrySequence

# Don't use the type keyword in order not to complicate the runtime check
_G = TypeVar("_G", bound=np.generic)
Array1D: TypeAlias = np.ndarray[tuple[int], np.dtype[_G]]  # noqa: UP040
Array2D: TypeAlias = np.ndarray[tuple[int, int], np.dtype[_G]]  # noqa: UP040
NDArray: TypeAlias = np.ndarray[tuple[Any, ...], np.dtype[_G]]  # noqa: UP040

type _ClassInfo = type | UnionType | tuple[_ClassInfo, ...]  # see isinstance

# Make stubs generic classes generic at runtime
setattr(BaseMultipartGeometry, "__class_getitem__", classmethod(GenericAlias))  # noqa: B010
setattr(GeometrySequence, "__class_getitem__", classmethod(GenericAlias))  # noqa: B010


def check[T](obj: T, cls: _ClassInfo, dtype: _ClassInfo | None = None) -> T:
    __tracebackhide__ = True
    origin = get_origin(cls)
    if origin is None or origin is Union or origin is UnionType:
        base = cls
    else:
        base = origin
    if not isinstance(obj, base):  # pyrefly:ignore[invalid-argument]
        raise TypeError(f"Expected type '{cls}' but got '{type(obj)}'")
    if origin is np.ndarray:
        # Check shape and dtype
        args = get_args(cls)
        shape_type = args[0] if len(args) >= 1 else None
        dtype_type = args[1] if len(args) >= 2 else None
        if (
            shape_type
            and get_origin(shape_type) is tuple
            and (tuple_args := get_args(shape_type))
            and ... not in tuple_args  # fixed-length tuple
            and (arr_ndim := getattr(obj, "ndim")) != (expected_ndim := len(tuple_args))  # noqa: B009
        ):
            raise TypeError(f"Array has wrong dimension {arr_ndim}, expected {expected_ndim}")

        if (
            dtype_type
            and get_origin(dtype_type) is np.dtype
            and (dtype_args := get_args(dtype_type))
            and isinstance((expected_dtype := dtype_args[0]), type)
            and issubclass(expected_dtype, np.generic)
            and (arr_dtype := getattr(obj, "dtype")) != expected_dtype  # noqa: B009
        ):
            raise TypeError(
                f"Array has wrong dtype '{arr_dtype}', expected '{expected_dtype.__name__}'"
            )

    if dtype is None:
        return obj

    value: Any
    if isinstance(obj, np.ndarray):
        value = np.asarray(obj).flatten()[0]  # pyright:ignore[reportUnknownArgumentType]
    elif hasattr(obj, "__iter__"):
        value = next(iter(cast(Iterable[Any], obj)))
    else:
        value = obj

    if not isinstance(value, dtype):  # pyrefly:ignore[invalid-argument]
        raise TypeError(f"Expected type '{dtype}' but got '{type(value)}'")
    return obj


class HasArray:
    def __init__(self, array: np.ndarray[Any, Any]) -> None:
        self.array = array

    def __array__(self) -> np.ndarray[Any, Any]:
        return self.array
