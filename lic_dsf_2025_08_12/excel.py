"""Excel value semantics shared by the generated model functions."""
from __future__ import annotations
import math
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP, localcontext
from enum import StrEnum
from fractions import Fraction
from functools import lru_cache
from importlib import import_module
from types import ModuleType
from typing import Any, Protocol, TypeAlias, TypeGuard, TypeVar, cast, runtime_checkable, Literal, NoReturn, overload
import numbers
import re

class AmbiguousWorkbookNeedle(ValueError):
    """More than one public key stores this workbook needle."""
MIN_OPERATOR_FASTPATH_CELLS = 64
NormalizedAddress: TypeAlias = str
SIG15_REL_GUARD: float = 2e-14
T = TypeVar('T')
V = TypeVar('V')

class CoreXlError(StrEnum):
    VALUE = '#VALUE!'
    REF = '#REF!'
    DIV = '#DIV/0!'
    NA = '#N/A'
    NAME = '#NAME?'
    NUM = '#NUM!'
    NULL = '#NULL!'

    @classmethod
    def from_text(cls, value: str) -> CoreXlError | None:
        upper = value.strip().upper()
        for err in cls:
            if err.value == upper:
                return err
        return None
Scalar: TypeAlias = float | int | str | bool | CoreXlError | None

class XlErrorException(Exception):
    """Exception form of an Excel error code.

    The exported runtime raises Excel errors as exceptions; the evaluator keeps
    `XlError` sentinel values and never raises this type.
    """
    code: CoreXlError

    def __init__(self, code: CoreXlError) -> None:
        """Initialize the exception with an Excel error code."""
        if not isinstance(code, CoreXlError):
            raise TypeError(f'Expected XlError, got {type(code).__name__}')
        self.code = code
        super().__init__(code.value)
_BLANK_KEY_FOR_RANK: tuple[float, str, bool] = (0.0, '', False)
_EXCEL_EPOCH = datetime(1899, 12, 30)
_EXCEL_EPOCH_DATE = date(1899, 12, 30)
_EXCEL_LOTUS_CUTOFF = datetime(1900, 3, 1)
_EXCEL_MAX_SERIAL = 2958465
_EXCEL_MIN_DATE = datetime(1900, 1, 1)
_EXCEL_PRE_LOTUS_EPOCH_DATE = date(1899, 12, 31)
_NF_COLOR_NAMES: frozenset[str] = frozenset({'black', 'blue', 'cyan', 'green', 'magenta', 'red', 'white', 'yellow'})
_NF_EPOCH_POST_BUG = date(1899, 12, 30)
_NF_EPOCH_PRE_BUG = date(1899, 12, 31)
_NF_MAX_DATE_SERIAL = 2958466.0
_NF_MONTH_ABBRS: tuple[str, ...] = ('', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
_NF_MONTH_NAMES: tuple[str, ...] = ('', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')
_NF_UNQUOTED_LITERALS: frozenset[str] = frozenset("$+-():!^&'~{}=<> ")
_NF_WEEKDAY_ABBRS: tuple[str, ...] = ('Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri')
_NF_WEEKDAY_NAMES: tuple[str, ...] = ('Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')
_NUMERIC_MEASURE_DTYPES = frozenset({'float', 'int', 'number'})

@runtime_checkable
class _NamedTensor(Protocol):
    """A generated `Series`: coordinate-keyed members that rebuild over one domain."""

    def items(self) -> Iterable[tuple[object, object]]:
        ...

    def with_values(self, values: Sequence[Any], /) -> Any:
        ...

@dataclass(frozen=True)
class _NfCondition:
    """Section condition such as `[>=1000]` or `[<0]`."""
    op: str
    threshold: float

@dataclass(frozen=True)
class _NfDateSpec:
    """Compiled date/time section layout."""
    tokens: tuple[_NfToken, ...]
    has_ampm: bool
    fsec_digits: int

@dataclass(frozen=True)
class _NfFractionSpec:
    """Compiled fraction layout such as `# ?/?` or `0 ?/4`."""
    int_tokens: tuple[_NfToken, ...]
    sep_tokens: tuple[_NfToken, ...]
    num_tokens: tuple[_NfToken, ...]
    denom_tokens: tuple[_NfToken, ...]
    trailing_tokens: tuple[_NfToken, ...]
    has_int_part: bool
    fixed_denom: int | None
    max_denom: int
    use_grouping: bool
    percent_count: int
    scale_commas: int

@dataclass(frozen=True)
class _NfNumericSpec:
    """Compiled fixed/mantissa/exponent numeric layout."""
    int_tokens: tuple[_NfToken, ...]
    frac_tokens: tuple[_NfToken, ...]
    has_dot: bool
    use_grouping: bool
    scale_commas: int
    percent_count: int
    int_placeholder_count: int
    frac_placeholder_count: int
    has_int_hash_or_q: bool

@dataclass(frozen=True)
class _NfSection:
    """One compiled section of an Excel custom format string."""
    kind: str
    condition: _NfCondition | None
    tokens: tuple[_NfToken, ...] = ()
    numeric: _NfNumericSpec | None = None
    exp_numeric: _NfNumericSpec | None = None
    exp_always_plus: bool = False
    fraction: _NfFractionSpec | None = None
    date_spec: _NfDateSpec | None = None

@dataclass(frozen=True)
class _NfToken:
    """Single lexed token inside a format section."""
    kind: str
    text: str
_NF_SYSDATE_TOKENS: tuple[_NfToken, ...] = (_NfToken('date', 'dddd'), _NfToken('lit', ','), _NfToken('lit', ' '), _NfToken('date', 'mmmm'), _NfToken('lit', ' '), _NfToken('date', 'd'), _NfToken('lit', ','), _NfToken('lit', ' '), _NfToken('date', 'yyyy'))
_NF_SYSTIME_TOKENS: tuple[_NfToken, ...] = (_NfToken('date', 'h'), _NfToken('lit', ':'), _NfToken('date', 'mm'), _NfToken('lit', ':'), _NfToken('date', 'ss'), _NfToken('lit', ' '), _NfToken('date', 'ampm:AM/PM'))
_PLAIN_SCALAR_TYPES = frozenset({bool, int, float, str, type(None)})
_SNAP_TO_ZERO_EXPONENT_GAP = 50
_SUBSTITUTE_ALL = object()

def _add_matched_sum_cell(total: float, value: CellValue) -> float | CoreXlError:
    """Add a matched SUMIF/SUMIFS cell: numbers add, errors propagate, others skip."""
    if isinstance(value, CoreXlError):
        return value
    if isinstance(value, numbers.Real) and (not isinstance(value, bool)):
        return total + float(value)
    return total

def _apply_cmp(op: str, cmp: int) -> bool:
    if op == '=':
        return cmp == 0
    if op == '<>':
        return cmp != 0
    if op == '<':
        return cmp < 0
    if op == '>':
        return cmp > 0
    if op == '<=':
        return cmp <= 0
    if op == '>=':
        return cmp >= 0
    raise ValueError(f'Unknown comparison operator: {op}')

def _enum_contains(value: object, allowed: object) -> bool:
    """Return whether `value` is an enum member without bool/int confusion.

    `1 in {True, False}` is true in Python because `bool` subclasses `int`.
    Membership requires the same runtime type as the declared member.
    """
    if not isinstance(allowed, (set, frozenset, list, tuple)):
        return False
    return any((type(value) is type(item) and value == item for item in allowed))

def _coerce_one(value: object, dtype: str, enum: object | None=None) -> object:
    """Apply safe scalar input coercions while preserving explicit enum members.

    Rewrites `int` to `float` when `dtype` is `float`, and empty string `""` to
    `None` for numeric dtypes (`float`, `int`, `number`). A value that is
    already a member of `enum` is returned unchanged so a later type-strict
    domain check still sees the caller's value and type.
    """
    if enum is not None and _enum_contains(value, enum):
        return value
    if isinstance(value, str) and value == '' and (dtype in _NUMERIC_MEASURE_DTYPES):
        return None
    if dtype == 'float' and (not isinstance(value, bool)) and isinstance(value, int):
        return float(value)
    return value

def _escape_sheet_for_formula(sheet: str) -> str:
    """Escape apostrophes for use inside quoted sheet names."""
    return sheet.replace("'", "''")

def _format_measure_domain(domain: Mapping[str, Any]) -> str:
    """Render a measure domain for error messages."""
    parts: list[str] = []
    if 'enum' in domain:
        values = domain['enum']
        rendered = ', '.join((repr(value) for value in sorted(values, key=repr)))
        parts.append(f'{{{rendered}}}')
    if 'between' in domain:
        bounds = domain['between']
        parts.append(f"between(min={bounds.get('min')!r}, max={bounds.get('max')!r})")
    if 'real_between' in domain:
        bounds = domain['real_between']
        parts.append(f"real_between(min={bounds.get('min')!r}, max={bounds.get('max')!r})")
    if not parts:
        return repr(dict(domain))
    if len(parts) == 1:
        return parts[0]
    return ' or '.join(parts)

def _in_closed_bounds(value: int | float, bounds: Mapping[str, Any]) -> bool:
    """Return whether `value` lies in an inclusive min/max interval."""
    lo = bounds.get('min')
    hi = bounds.get('max')
    return (lo is None or value >= lo) and (hi is None or value <= hi)

def _is_between_int(value: object) -> TypeGuard[int]:
    """Return whether `value` is a non-bool integer (`between` membership)."""
    return isinstance(value, int) and (not isinstance(value, bool))

def _is_mapping(value: object) -> TypeGuard[Mapping[str, object]]:
    return isinstance(value, Mapping) and (not isinstance(value, (str, bytes, bytearray)))

def _is_measure_sequence(value: object) -> TypeGuard[Sequence[object]]:
    return isinstance(value, Sequence) and (not isinstance(value, (str, bytes, bytearray)))

def _is_na_error(value: object) -> bool:
    """True only for the `#N/A` sentinel, not the literal text `"#N/A"`."""
    return isinstance(value, CoreXlError) and value is CoreXlError.NA

def _is_named_tensor(value: object) -> TypeGuard[_NamedTensor]:
    return isinstance(value, _NamedTensor) and (not _is_mapping(value))

def _coerce_measure(value: object, dtype: str, enum: object | None) -> object:
    if _is_named_tensor(value):
        return value.with_values(tuple((_coerce_one(member, dtype, enum) for _coord, member in value.items())))
    if _is_measure_sequence(value):
        members = [_coerce_one(member, dtype, enum) for member in value]
        if isinstance(value, tuple):
            return tuple(members)
        if isinstance(value, list):
            return members
        rebuild = cast('Callable[[list[object]], object]', type(value))
        return rebuild(members)
    return _coerce_one(value, dtype, enum)

def _is_real_number(value: object) -> TypeGuard[int | float]:
    """Return whether `value` is a non-bool int or float (`real_between`)."""
    return isinstance(value, (int, float)) and (not isinstance(value, bool))

def _is_union_measure_domain(domain: Mapping[str, Any]) -> bool:
    """Return whether `domain` offers more than one alternative arm."""
    return sum((key in domain for key in ('enum', 'between', 'real_between'))) > 1

def _key_before(left: tuple[int, float | str | bool], right: tuple[int, float | str | bool]) -> bool:
    """Whether `left` sorts before `right` in Excel's number < text < logical order."""
    if left[0] != right[0]:
        return left[0] < right[0]
    return cast(float, left[1]) < cast(float, right[1])

def _ndarray_grid_shape(value: object) -> tuple[int, int] | None:
    """Read a 1-D/2-D ndarray-like shape as ``(nrows, ncols)`` without converting it.

    Lets `Grid` hold the array itself instead of eagerly copying every cell into
    nested lists. 1-D buffers read as single-column grids, matching
    `_as_nested_rows_from_ndarray`. Returns `None` for anything else (including
    3-D buffers) so callers keep the nested-list path.
    """
    ndim = getattr(value, 'ndim', None)
    if ndim not in (1, 2) or not callable(getattr(value, 'tolist', None)):
        return None
    shape = getattr(value, 'shape', None)
    if not isinstance(shape, tuple) or len(shape) != ndim:
        return None
    if not all((isinstance(extent, int) for extent in shape)):
        return None
    if ndim == 1:
        return (shape[0], 1)
    return (shape[0], shape[1])

def _nf_compile_date_section(tokens: list[_NfToken], condition: _NfCondition | None) -> _NfSection | None:
    """Compile a section containing date/time tokens."""
    if any((t.kind in ('general', 'exp', 'at') for t in tokens)):
        return None
    resolved: list[_NfToken] = []
    i = 0
    n = len(tokens)
    while i < n:
        tok = tokens[i]
        if tok.kind == 'dot' and resolved and (resolved[-1].kind == 'date') and (resolved[-1].text in ('s', 'ss') or resolved[-1].text.startswith('es:')):
            j = i + 1
            while j < n and tokens[j].kind == 'digit' and (tokens[j].text == '0'):
                j += 1
            zeros = j - (i + 1)
            if zeros > 3:
                return None
            if zeros > 0:
                resolved.append(_NfToken('date', f'fsec:{zeros}'))
                i = j
                continue
            resolved.append(_NfToken('lit', '.'))
            i += 1
        elif tok.kind in ('digit', 'lit_digit'):
            return None
        elif tok.kind in ('comma', 'slash', 'dot', 'percent'):
            resolved.append(_NfToken('lit', tok.text))
            i += 1
        else:
            resolved.append(tok)
            i += 1
    date_indices = [idx for idx, t in enumerate(resolved) if t.kind == 'date']
    for pos, idx in enumerate(date_indices):
        code = resolved[idx].text
        if code not in ('m', 'mm'):
            continue
        prev_code = resolved[date_indices[pos - 1]].text if pos > 0 else ''
        next_code = resolved[date_indices[pos + 1]].text if pos + 1 < len(date_indices) else ''
        is_minute = prev_code in ('h', 'hh') or prev_code.startswith('eh:') or next_code in ('s', 'ss') or next_code.startswith('es:')
        if is_minute:
            resolved[idx] = _NfToken('date', 'min' if code == 'm' else 'mmin')
        else:
            resolved[idx] = _NfToken('date', 'mon' if code == 'm' else 'mmon')
    has_ampm = any((t.kind == 'date' and t.text.startswith('ampm:') for t in resolved))
    fsec_digits = max((int(t.text.split(':')[1]) for t in resolved if t.kind == 'date' and t.text.startswith('fsec:')), default=0)
    return _NfSection(kind='date', condition=condition, date_spec=_NfDateSpec(tokens=tuple(resolved), has_ampm=has_ampm, fsec_digits=fsec_digits))

def _nf_compile_numeric_spec(tokens: list[_NfToken], *, allow_dot: bool=True) -> _NfNumericSpec | None:
    """Compile a numeric token list (fixed, mantissa, or exponent) into `_NfNumericSpec`."""
    percent_count = 0
    normalized: list[_NfToken] = []
    dot_indices: list[int] = []
    for tok in tokens:
        if tok.kind == 'percent':
            percent_count += 1
            normalized.append(_NfToken('lit', '%'))
        elif tok.kind == 'slash':
            normalized.append(_NfToken('lit', '/'))
        elif tok.kind == 'lit_digit':
            normalized.append(_NfToken('lit', tok.text))
        elif tok.kind == 'dot':
            dot_indices.append(len(normalized))
            normalized.append(tok)
        else:
            normalized.append(tok)
    if len(dot_indices) > 1 or (dot_indices and (not allow_dot)):
        return None
    has_dot = bool(dot_indices)
    if has_dot:
        dot_idx = dot_indices[0]
        int_raw = normalized[:dot_idx]
        frac_raw = normalized[dot_idx + 1:]
    else:
        int_raw = normalized
        frac_raw = []
    use_grouping = False
    scale_commas = 0
    int_digit_indices = [i for i, t in enumerate(int_raw) if t.kind == 'digit']
    int_tokens: list[_NfToken] = []
    if int_digit_indices:
        first_d = int_digit_indices[0]
        last_d = int_digit_indices[-1]
        trailing_end = last_d + 1
        while trailing_end < len(int_raw) and int_raw[trailing_end].kind == 'comma':
            trailing_end += 1
        scale_commas += trailing_end - (last_d + 1)
        for idx, tok in enumerate(int_raw):
            if tok.kind == 'comma':
                if first_d < idx < last_d:
                    use_grouping = True
                elif last_d < idx < trailing_end:
                    continue
                else:
                    int_tokens.append(_NfToken('lit', ','))
            else:
                int_tokens.append(tok)
    else:
        for tok in int_raw:
            int_tokens.append(_NfToken('lit', ',') if tok.kind == 'comma' else tok)
    frac_digit_indices = [i for i, t in enumerate(frac_raw) if t.kind == 'digit']
    frac_tokens: list[_NfToken] = []
    if frac_digit_indices:
        last_fd = frac_digit_indices[-1]
        f_trailing_end = last_fd + 1
        while f_trailing_end < len(frac_raw) and frac_raw[f_trailing_end].kind == 'comma':
            f_trailing_end += 1
        scale_commas += f_trailing_end - (last_fd + 1)
        for idx, tok in enumerate(frac_raw):
            if tok.kind == 'comma':
                if last_fd < idx < f_trailing_end:
                    continue
                frac_tokens.append(_NfToken('lit', ','))
            else:
                frac_tokens.append(tok)
    else:
        for tok in frac_raw:
            frac_tokens.append(_NfToken('lit', ',') if tok.kind == 'comma' else tok)
    has_int_hash_or_q = any((t.kind == 'digit' and t.text in ('#', '?') for t in int_tokens))
    return _NfNumericSpec(int_tokens=tuple(int_tokens), frac_tokens=tuple(frac_tokens), has_dot=has_dot, use_grouping=use_grouping, scale_commas=scale_commas, percent_count=percent_count, int_placeholder_count=len(int_digit_indices), frac_placeholder_count=len(frac_digit_indices), has_int_hash_or_q=has_int_hash_or_q)

def _nf_condition_is_strictly_negative(cond: _NfCondition) -> bool:
    """Return True when a condition can only match negative values."""
    if cond.op == '<' and cond.threshold <= 0:
        return True
    if cond.op == '<=' and cond.threshold < 0:
        return True
    return cond.op == '=' and cond.threshold < 0

def _nf_condition_matches(cond: _NfCondition, value: float) -> bool:
    """Return True if *value* satisfies *cond*."""
    op = cond.op
    t = cond.threshold
    if op == '<':
        return value < t
    if op == '<=':
        return value <= t
    if op == '>':
        return value > t
    if op == '>=':
        return value >= t
    if op == '=':
        return value == t
    if op == '<>':
        return value != t
    return False

def _nf_format_section_for_text(sec: _NfSection, text: str) -> str:
    """Render a non-numeric string *text* with a text section."""
    if sec.kind == 'empty':
        return ''
    if sec.kind == 'text':
        return ''.join((text if t.kind == 'at' else t.text for t in sec.tokens))
    if sec.kind == 'general':
        return ''.join((text if t.kind == 'general' else t.text for t in sec.tokens))
    if sec.kind == 'literal':
        return ''.join((t.text for t in sec.tokens))
    return text

def _nf_parse_bracket(inner: str) -> tuple[str, object] | None:
    """Classify the contents of a `[...]` bracket token.

    Returns `("elapsed", code)`, `("sysdate", "F800")`, `("systime", "F400")`,
    `("lit", text)`, `("cond", _NfCondition)`, `("ignore", None)`, or `None`
    for invalid bracket syntax.
    """
    if not inner:
        return None
    lower = inner.lower()
    if lower[0] in ('h', 'm', 's') and all((c == lower[0] for c in lower)):
        return ('elapsed', f'e{lower[0]}:{len(lower)}')
    if inner[0] == '$':
        sym, sep, locale = inner[1:].partition('-')
        if not sym and sep:
            code = locale.upper().lstrip('0')
            if code == 'F800':
                return ('sysdate', 'F800')
            if code == 'F400':
                return ('systime', 'F400')
        return ('lit', sym) if sym else ('ignore', None)
    for op in ('<=', '>=', '<>', '<', '>', '='):
        if inner.startswith(op):
            rhs = inner[len(op):].strip()
            if not rhs:
                return None
            try:
                val = float(rhs)
            except ValueError:
                return None
            if not math.isfinite(val):
                return None
            return ('cond', _NfCondition(op, val))
    if lower in _NF_COLOR_NAMES:
        return ('ignore', None)
    if lower.startswith('color'):
        rest = lower[5:].strip()
        if rest.isdigit() and 1 <= int(rest) <= 56:
            return ('ignore', None)
    return None

def _nf_lex_section(sec: str) -> tuple[list[_NfToken], _NfCondition | None] | None:
    """Lex a single format section into tokens and an optional condition."""
    tokens: list[_NfToken] = []
    condition: _NfCondition | None = None
    i = 0
    n = len(sec)
    while i < n:
        ch = sec[i]
        if ch == '"':
            end = sec.find('"', i + 1)
            if end == -1:
                return None
            if end > i + 1:
                tokens.append(_NfToken('lit', sec[i + 1:end]))
            i = end + 1
        elif ch == '\\':
            if i + 1 >= n:
                return None
            tokens.append(_NfToken('lit', sec[i + 1]))
            i += 2
        elif ch == '_':
            if i + 1 >= n:
                return None
            tokens.append(_NfToken('lit', ' '))
            i += 2
        elif ch == '*':
            if i + 1 >= n:
                return None
            i += 2
        elif ch == '[':
            end = sec.find(']', i + 1)
            if end == -1:
                return None
            parsed = _nf_parse_bracket(sec[i + 1:end])
            if parsed is None:
                return None
            kind, payload = parsed
            if kind == 'elapsed':
                assert isinstance(payload, str)
                tokens.append(_NfToken('date', payload))
            elif kind in ('sysdate', 'systime'):
                assert isinstance(payload, str)
                tokens.append(_NfToken(kind, payload))
            elif kind == 'lit':
                assert isinstance(payload, str)
                tokens.append(_NfToken('lit', payload))
            elif kind == 'cond':
                if condition is not None:
                    return None
                assert isinstance(payload, _NfCondition)
                condition = payload
            i = end + 1
        elif sec[i:i + 7].lower() == 'general':
            tokens.append(_NfToken('general', 'General'))
            i += 7
        elif sec[i:i + 5].lower() == 'am/pm':
            tokens.append(_NfToken('date', f'ampm:{sec[i:i + 2]}/{sec[i + 3:i + 5]}'))
            i += 5
        elif sec[i:i + 3].lower() == 'a/p':
            tokens.append(_NfToken('date', f'ampm:{sec[i]}/{sec[i + 2]}'))
            i += 3
        elif ch == 'E' and i + 1 < n and (sec[i + 1] in ('+', '-')):
            tokens.append(_NfToken('exp', 'E' + sec[i + 1]))
            i += 2
        elif ch.lower() in ('y', 'm', 'd', 'h', 's'):
            letter = ch.lower()
            j = i + 1
            while j < n and sec[j].lower() == letter:
                j += 1
            run = j - i
            if letter == 'y':
                code = 'yy' if run <= 2 else 'yyyy'
            elif letter == 'm':
                if run == 1:
                    code = 'm'
                elif run == 2:
                    code = 'mm'
                elif run == 3:
                    code = 'mmm'
                elif run == 5:
                    code = 'mmmmm'
                else:
                    code = 'mmmm'
            elif letter == 'd':
                code = 'd' * min(run, 4)
            elif letter == 'h':
                code = 'h' if run == 1 else 'hh'
            else:
                code = 's' if run == 1 else 'ss'
            tokens.append(_NfToken('date', code))
            i = j
        elif ch in ('0', '#', '?'):
            tokens.append(_NfToken('digit', ch))
            i += 1
        elif '1' <= ch <= '9':
            tokens.append(_NfToken('lit_digit', ch))
            i += 1
        elif ch == '.':
            tokens.append(_NfToken('dot', '.'))
            i += 1
        elif ch == ',':
            tokens.append(_NfToken('comma', ','))
            i += 1
        elif ch == '%':
            tokens.append(_NfToken('percent', '%'))
            i += 1
        elif ch == '/':
            tokens.append(_NfToken('slash', '/'))
            i += 1
        elif ch == '@':
            tokens.append(_NfToken('at', '@'))
            i += 1
        elif ch in _NF_UNQUOTED_LITERALS or ord(ch) > 127:
            tokens.append(_NfToken('lit', ch))
            i += 1
        else:
            return None
    return (tokens, condition)

def _nf_quantize_decimal(value: Decimal, decimals: int) -> Decimal:
    """Round *value* to *decimals* places using Excel's half-away-from-zero rule."""
    needed_prec = max(28, abs(value.adjusted()) + decimals + 20) if value != 0 else max(28, decimals + 20)
    with localcontext() as ctx:
        ctx.prec = needed_prec
        return value.quantize(Decimal(1).scaleb(-decimals), rounding='ROUND_HALF_UP')

def _nf_render_frac_tokens(tokens: tuple[_NfToken, ...], frac_digits: str) -> str:
    """Fill fractional placeholders left-to-right, trimming trailing `#`/`?` zeros."""
    d_positions = [i for i, t in enumerate(tokens) if t.kind == 'digit']
    f_count = len(d_positions)
    last_req = -1
    for k in range(f_count - 1, -1, -1):
        if tokens[d_positions[k]].text == '0' or frac_digits[k] != '0':
            last_req = k
            break
    out: list[str] = []
    slot_idx = 0
    for tok in tokens:
        if tok.kind == 'digit':
            if slot_idx <= last_req:
                out.append(frac_digits[slot_idx])
            elif tok.text == '?':
                out.append(' ')
            slot_idx += 1
        else:
            out.append(tok.text)
    return ''.join(out)

def _nf_render_int_tokens(tokens: tuple[_NfToken, ...], int_digits: str, *, use_grouping: bool) -> str:
    """Fill integer placeholders right-to-left with optional thousands grouping."""
    d_positions = [i for i, t in enumerate(tokens) if t.kind == 'digit']
    sig_int = '' if int_digits == '0' else int_digits
    p_count = len(d_positions)
    if p_count == 0:
        if sig_int and use_grouping:
            sig_int = f'{int(sig_int):,}'
        return ''.join((t.text for t in tokens)) + sig_int
    first_zero = p_count
    for k, pos in enumerate(d_positions):
        if tokens[pos].text == '0':
            first_zero = k
            break
    min_digits = max(len(sig_int), p_count - first_zero)
    display_int = sig_int.zfill(min_digits) if min_digits > 0 else ''
    length = len(display_int)
    d_chunks: list[str] = []
    for j, ch in enumerate(display_int):
        if use_grouping and j > 0 and ((length - j) % 3 == 0):
            d_chunks.append(',' + ch)
        else:
            d_chunks.append(ch)
    overflow = ''
    slots: list[str] = [''] * p_count
    if length > p_count:
        overflow = ''.join(d_chunks[:length - p_count])
        for k in range(p_count):
            slots[k] = d_chunks[length - p_count + k]
    else:
        pad = p_count - length
        for k in range(pad):
            slots[k] = ' ' if tokens[d_positions[k]].text == '?' else ''
        for k in range(length):
            slots[pad + k] = d_chunks[k]
    out: list[str] = []
    slot_idx = 0
    for tok in tokens:
        if tok.kind == 'digit':
            if slot_idx == 0 and overflow:
                out.append(overflow)
            out.append(slots[slot_idx])
            slot_idx += 1
        else:
            out.append(tok.text)
    return ''.join(out)

def _nf_format_fraction(abs_val: Decimal, spec: _NfFractionSpec) -> tuple[str, bool]:
    """Format non-negative *abs_val* using a fraction layout."""
    scale_exp = 2 * spec.percent_count - 3 * spec.scale_commas
    scaled = abs_val.scaleb(scale_exp) if scale_exp else abs_val
    if spec.has_int_part:
        int_part = int(scaled.to_integral_value(rounding='ROUND_FLOOR'))
        rem = scaled - Decimal(int_part)
    else:
        int_part = 0
        rem = scaled
    if spec.fixed_denom is not None:
        denom = spec.fixed_denom
        num = int(_nf_quantize_decimal(rem * Decimal(denom), 0))
        if spec.has_int_part and num >= denom:
            int_part += num // denom
            num %= denom
    else:
        frac = Fraction(rem).limit_denominator(spec.max_denom)
        num = frac.numerator
        denom = frac.denominator
        if spec.has_int_part and num >= denom:
            int_part += num // denom
            num %= denom
    is_zero = int_part == 0 and num == 0
    int_text = _nf_render_int_tokens(spec.int_tokens, str(int_part), use_grouping=spec.use_grouping) if spec.has_int_part else ''
    sep_text = ''.join((t.text for t in spec.sep_tokens))
    trail_text = ''.join((t.text for t in spec.trailing_tokens))
    if spec.has_int_part and num == 0:
        has_q = any((t.text == '?' for t in spec.num_tokens)) or any((t.kind == 'digit' and t.text == '?' for t in spec.denom_tokens))
        if has_q:
            num_blank = ''.join((' ' if t.text == '?' else '' for t in spec.num_tokens))
            denom_blank = ''.join((' ' if t.kind in ('lit', 'lit_digit') or t.text == '?' else '' for t in spec.denom_tokens))
            sep_blank = ' ' * len(sep_text)
            return (f'{int_text}{sep_blank}{num_blank} {denom_blank}{trail_text}', is_zero)
        return (f'{int_text}{trail_text}', is_zero)
    num_text = _nf_render_int_tokens(spec.num_tokens, str(num), use_grouping=False)
    if spec.fixed_denom is not None:
        denom_text = str(denom)
    else:
        d_str = str(denom)
        d_len = len(spec.denom_tokens)
        if len(d_str) < d_len and any((t.text == '?' for t in spec.denom_tokens)):
            denom_text = d_str + ' ' * (d_len - len(d_str))
        else:
            denom_text = _nf_render_int_tokens(spec.denom_tokens, d_str, use_grouping=False)
    return (f'{int_text}{sep_text}{num_text}/{denom_text}{trail_text}', is_zero)

def _nf_select_numeric_section(sections: tuple[_NfSection, ...], value: float) -> tuple[_NfSection, bool] | None:
    """Select the section for numeric *value* and whether to prepend `-` if negative.

    Returns `(section, auto_minus)` or `None` if no conditional section matched.
    """
    has_conditions = any((s.condition is not None for s in sections))
    if not has_conditions:
        count = len(sections)
        if count == 1:
            return (sections[0], value < 0)
        if count == 2:
            if value < 0:
                return (sections[1], False)
            return (sections[0], False)
        if value > 0:
            return (sections[0], False)
        if value < 0:
            return (sections[1], False)
        return (sections[2], False)
    for sec in sections:
        if sec.condition is not None:
            if _nf_condition_matches(sec.condition, value):
                suppress_minus = value < 0 and _nf_condition_is_strictly_negative(sec.condition)
                return (sec, value < 0 and (not suppress_minus))
        else:
            return (sec, value < 0)
    return None

def _nf_serial_to_ymd_weekday(serial_days: int) -> tuple[int, int, int, int]:
    """Convert non-negative Excel integer day serial to `(year, month, day, weekday)`.

    Handles Excel's 1900 date system including serial `0` (`1900-01-00`) and
    the Lotus 1-2-3 leap-year bug at serial `60` (`1900-02-29`).
    `weekday` is `0=Saturday .. 6=Friday` (`serial_days % 7`).
    """
    weekday = serial_days % 7
    if serial_days == 0:
        return (1900, 1, 0, weekday)
    if serial_days < 60:
        d = _NF_EPOCH_PRE_BUG + timedelta(days=serial_days)
        return (d.year, d.month, d.day, weekday)
    if serial_days == 60:
        return (1900, 2, 29, weekday)
    d = _NF_EPOCH_POST_BUG + timedelta(days=serial_days)
    return (d.year, d.month, d.day, weekday)

def _nf_split_decimal(rounded: Decimal, frac_count: int) -> tuple[str, str]:
    """Return `(int_digits, frac_digits)` for a non-negative quantized `Decimal`."""
    text = f'{rounded:f}'
    if frac_count == 0:
        return (text, '')
    int_part, _, frac_part = text.partition('.')
    return (int_part, frac_part.ljust(frac_count, '0')[:frac_count])

def _nf_format_date(value: float, spec: _NfDateSpec) -> str | CoreXlError:
    """Format an Excel serial number using a compiled date/time section.

    Rounds total seconds once to `spec.fsec_digits` (nearest second when no
    fractional seconds are displayed) before splitting date and time fields,
    keeping `yyyy-mm-dd`, `hh:mm`, and `hh:mm:ss` on one consistent clock.
    """
    if not math.isfinite(value) or value < 0.0 or value >= _NF_MAX_DATE_SERIAL:
        return CoreXlError.VALUE
    dec_serial = Decimal(f'{value:.15g}')
    total_sec_dec = dec_serial * Decimal(86400)
    rounded_sec = _nf_quantize_decimal(total_sec_dec, spec.fsec_digits)
    total_int_sec = int(rounded_sec.to_integral_value(rounding='ROUND_FLOOR'))
    serial_days, rem_sec = divmod(total_int_sec, 86400)
    if serial_days >= int(_NF_MAX_DATE_SERIAL):
        return CoreXlError.VALUE
    fsec_str = _nf_split_decimal(rounded_sec, spec.fsec_digits)[1] if spec.fsec_digits > 0 else ''
    year, month, day, weekday = _nf_serial_to_ymd_weekday(serial_days)
    hour24, rem = divmod(rem_sec, 3600)
    minute, second = divmod(rem, 60)
    hour12 = hour24 % 12
    if hour12 == 0:
        hour12 = 12
    is_pm = hour24 >= 12
    out: list[str] = []
    for tok in spec.tokens:
        if tok.kind == 'lit':
            out.append(tok.text)
            continue
        code = tok.text
        if code == 'yyyy':
            out.append(f'{year:04d}')
        elif code == 'yy':
            out.append(f'{year % 100:02d}')
        elif code == 'mon':
            out.append(str(month))
        elif code == 'mmon':
            out.append(f'{month:02d}')
        elif code == 'mmm':
            out.append(_NF_MONTH_ABBRS[month])
        elif code == 'mmmm':
            out.append(_NF_MONTH_NAMES[month])
        elif code == 'mmmmm':
            out.append(_NF_MONTH_NAMES[month][0])
        elif code == 'd':
            out.append(str(day))
        elif code == 'dd':
            out.append(f'{day:02d}')
        elif code == 'ddd':
            out.append(_NF_WEEKDAY_ABBRS[weekday])
        elif code == 'dddd':
            out.append(_NF_WEEKDAY_NAMES[weekday])
        elif code == 'h':
            out.append(str(hour12 if spec.has_ampm else hour24))
        elif code == 'hh':
            out.append(f'{(hour12 if spec.has_ampm else hour24):02d}')
        elif code == 'min':
            out.append(str(minute))
        elif code == 'mmin':
            out.append(f'{minute:02d}')
        elif code == 's':
            out.append(str(second))
        elif code == 'ss':
            out.append(f'{second:02d}')
        elif code.startswith('fsec:'):
            width = int(code[5:])
            out.append(f'.{fsec_str[:width]}')
        elif code.startswith('ampm:'):
            am_txt, pm_txt = code[5:].split('/', 1)
            out.append(pm_txt if is_pm else am_txt)
        elif code.startswith('eh:'):
            width = int(code[3:])
            out.append(str(total_int_sec // 3600).zfill(width))
        elif code.startswith('em:'):
            width = int(code[3:])
            out.append(str(total_int_sec // 60).zfill(width))
        elif code.startswith('es:'):
            width = int(code[3:])
            out.append(str(total_int_sec).zfill(width))
    return ''.join(out)

def _nf_format_fixed(abs_val: Decimal, spec: _NfNumericSpec) -> tuple[str, bool]:
    """Format non-negative *abs_val* with *spec*; return `(text, is_zero)`."""
    scale_exp = 2 * spec.percent_count - 3 * spec.scale_commas
    scaled = abs_val.scaleb(scale_exp) if scale_exp else abs_val
    rounded = _nf_quantize_decimal(scaled, spec.frac_placeholder_count)
    int_digits, frac_digits = _nf_split_decimal(rounded, spec.frac_placeholder_count)
    int_text = _nf_render_int_tokens(spec.int_tokens, int_digits, use_grouping=spec.use_grouping)
    if spec.has_dot:
        frac_text = _nf_render_frac_tokens(spec.frac_tokens, frac_digits)
        return (f'{int_text}.{frac_text}', rounded == 0)
    return (int_text, rounded == 0)

def _nf_format_sci(abs_val: Decimal, mantissa_spec: _NfNumericSpec, exp_spec: _NfNumericSpec, *, always_plus: bool) -> tuple[str, bool]:
    """Format non-negative *abs_val* in scientific or engineering notation."""
    scale_exp = 2 * (mantissa_spec.percent_count + exp_spec.percent_count) - 3 * (mantissa_spec.scale_commas + exp_spec.scale_commas)
    scaled = abs_val.scaleb(scale_exp) if scale_exp else abs_val
    int_slots = mantissa_spec.int_placeholder_count
    frac_slots = mantissa_spec.frac_placeholder_count
    engineering = int_slots > 1 and mantissa_spec.has_int_hash_or_q
    if scaled == 0:
        exp = 0
        rounded_mantissa = _nf_quantize_decimal(Decimal(0), frac_slots)
    else:
        adjusted = scaled.adjusted()
        if engineering:
            exp = adjusted // int_slots * int_slots
            step = int_slots
        else:
            exp = adjusted - (int_slots - 1)
            step = 1
        mantissa = scaled.scaleb(-exp)
        rounded_mantissa = _nf_quantize_decimal(mantissa, frac_slots)
        overflow_limit = Decimal(10) ** int_slots
        if rounded_mantissa >= overflow_limit:
            exp += step
            rounded_mantissa = _nf_quantize_decimal(scaled.scaleb(-exp), frac_slots)
    int_digits, frac_digits = _nf_split_decimal(rounded_mantissa, frac_slots)
    int_text = _nf_render_int_tokens(mantissa_spec.int_tokens, int_digits, use_grouping=mantissa_spec.use_grouping)
    if mantissa_spec.has_dot:
        frac_text = _nf_render_frac_tokens(mantissa_spec.frac_tokens, frac_digits)
        mantissa_text = f'{int_text}.{frac_text}'
    else:
        mantissa_text = int_text
    exp_sign = '-' if exp < 0 else '+' if always_plus else ''
    exp_digits = str(abs(exp))
    exp_text = _nf_render_int_tokens(exp_spec.int_tokens, exp_digits, use_grouping=False)
    return (f'{mantissa_text}E{exp_sign}{exp_text}', rounded_mantissa == 0)

def _nf_split_numeric_and_text_sections(sections: tuple[_NfSection, ...]) -> tuple[tuple[_NfSection, ...], _NfSection | None]:
    """Split compiled sections into `(numeric_sections, text_section)`.

    In 2- and 3-section formats, a trailing unconditional `@` section (such as
    `h:mm;@` or `0.00;@`) acts as the text section rather than a numeric slot.
    """
    count = len(sections)
    if count == 4:
        return (sections[:3], sections[3])
    if count in (2, 3) and sections[-1].kind == 'text' and (sections[-1].condition is None):
        return (sections[:-1], sections[-1])
    if count == 1 and sections[0].kind == 'text':
        return (sections, sections[0])
    return (sections, None)

def _nf_split_sections(fmt: str) -> list[str] | None:
    """Split *fmt* on unescaped, unquoted, unbracketed `;` into 1..4 sections."""
    sections: list[str] = []
    buf: list[str] = []
    in_quote = False
    in_bracket = False
    i = 0
    n = len(fmt)
    while i < n:
        ch = fmt[i]
        if in_quote:
            buf.append(ch)
            if ch == '"':
                in_quote = False
            i += 1
            continue
        if in_bracket:
            buf.append(ch)
            if ch == ']':
                in_bracket = False
            i += 1
            continue
        if ch == '"':
            in_quote = True
            buf.append(ch)
            i += 1
        elif ch == '[':
            in_bracket = True
            buf.append(ch)
            i += 1
        elif ch in ('\\', '_', '*'):
            if i + 1 >= n:
                return None
            buf.append(ch)
            buf.append(fmt[i + 1])
            i += 2
        elif ch == ';':
            sections.append(''.join(buf))
            buf.clear()
            i += 1
        else:
            buf.append(ch)
            i += 1
    if in_quote or in_bracket:
        return None
    sections.append(''.join(buf))
    if len(sections) > 4:
        return None
    return sections

def _nf_try_compile_fraction(tokens: list[_NfToken], condition: _NfCondition | None) -> _NfSection | None:
    """Compile a fraction format section if *tokens* represent one, else `None`."""
    slash_indices = [i for i, t in enumerate(tokens) if t.kind == 'slash']
    if len(slash_indices) != 1:
        return None
    if any((t.kind == 'dot' for t in tokens)):
        return None
    slash_idx = slash_indices[0]
    before = tokens[:slash_idx]
    after = tokens[slash_idx + 1:]
    num_end = len(before)
    num_start = num_end
    while num_start > 0 and before[num_start - 1].kind == 'digit':
        num_start -= 1
    if num_start == num_end:
        return None
    num_tokens = before[num_start:num_end]
    denom_end = 0
    while denom_end < len(after) and after[denom_end].kind in ('digit', 'lit_digit'):
        denom_end += 1
    if denom_end == 0:
        return None
    denom_raw = after[:denom_end]
    trailing_raw = after[denom_end:]
    has_fixed_digit = any((t.kind == 'lit_digit' for t in denom_raw))
    if has_fixed_digit:
        denom_str = ''.join((t.text for t in denom_raw))
        if not denom_str.isdigit() or int(denom_str) <= 0:
            return None
        fixed_denom: int | None = int(denom_str)
        max_denom = fixed_denom
    else:
        fixed_denom = None
        max_denom = 10 ** len(denom_raw) - 1
    prefix = before[:num_start]
    int_digit_indices = [i for i, t in enumerate(prefix) if t.kind == 'digit']
    has_int_part = bool(int_digit_indices)
    use_grouping = False
    percent_count = 0
    scale_commas = 0
    if has_int_part:
        last_int_d = int_digit_indices[-1]
        first_int_d = int_digit_indices[0]
        trailing_c = last_int_d + 1
        while trailing_c < len(prefix) and prefix[trailing_c].kind == 'comma':
            trailing_c += 1
        scale_commas += trailing_c - (last_int_d + 1)
        int_tokens: list[_NfToken] = []
        for idx, tok in enumerate(prefix[:trailing_c]):
            if tok.kind == 'comma':
                if first_int_d < idx < last_int_d:
                    use_grouping = True
                elif last_int_d < idx < trailing_c:
                    continue
                else:
                    int_tokens.append(_NfToken('lit', ','))
            elif tok.kind == 'percent':
                percent_count += 1
                int_tokens.append(_NfToken('lit', '%'))
            elif tok.kind == 'lit_digit':
                int_tokens.append(_NfToken('lit', tok.text))
            else:
                int_tokens.append(tok)
        sep_tokens: list[_NfToken] = []
        for tok in prefix[trailing_c:]:
            if tok.kind == 'percent':
                percent_count += 1
                sep_tokens.append(_NfToken('lit', '%'))
            elif tok.kind in ('comma', 'lit_digit'):
                sep_tokens.append(_NfToken('lit', tok.text))
            else:
                sep_tokens.append(tok)
    else:
        int_tokens = []
        sep_tokens = []
        for tok in prefix:
            if tok.kind == 'percent':
                percent_count += 1
                sep_tokens.append(_NfToken('lit', '%'))
            elif tok.kind in ('comma', 'lit_digit'):
                sep_tokens.append(_NfToken('lit', tok.text))
            else:
                sep_tokens.append(tok)
    trailing_tokens: list[_NfToken] = []
    for tok in trailing_raw:
        if tok.kind == 'percent':
            percent_count += 1
            trailing_tokens.append(_NfToken('lit', '%'))
        elif tok.kind in ('comma', 'lit_digit'):
            trailing_tokens.append(_NfToken('lit', tok.text))
        else:
            trailing_tokens.append(tok)
    return _NfSection(kind='fraction', condition=condition, fraction=_NfFractionSpec(int_tokens=tuple(int_tokens), sep_tokens=tuple(sep_tokens), num_tokens=tuple(num_tokens), denom_tokens=tuple(denom_raw), trailing_tokens=tuple(trailing_tokens), has_int_part=has_int_part, fixed_denom=fixed_denom, max_denom=max_denom, use_grouping=use_grouping, percent_count=percent_count, scale_commas=scale_commas))

def _nf_compile_section(sec: str) -> _NfSection | None:
    """Lex and compile one format section."""
    lexed = _nf_lex_section(sec)
    if lexed is None:
        return None
    tokens, condition = lexed
    if not tokens:
        return _NfSection(kind='empty', condition=condition)
    has_sys = any((t.kind in ('sysdate', 'systime') for t in tokens))
    if has_sys:
        has_explicit = any((t.kind in ('date', 'digit', 'general', 'at', 'exp') for t in tokens))
        expanded: list[_NfToken] = []
        for tok in tokens:
            if tok.kind == 'sysdate':
                if not has_explicit:
                    expanded.extend(_NF_SYSDATE_TOKENS)
            elif tok.kind == 'systime':
                if not has_explicit:
                    expanded.extend(_NF_SYSTIME_TOKENS)
            else:
                expanded.append(tok)
        tokens = expanded
        if not tokens:
            return _NfSection(kind='empty', condition=condition)
    has_date = any((t.kind == 'date' for t in tokens))
    has_digit = any((t.kind == 'digit' for t in tokens))
    has_general = any((t.kind == 'general' for t in tokens))
    has_at = any((t.kind == 'at' for t in tokens))
    has_exp = any((t.kind == 'exp' for t in tokens))
    if has_date:
        return _nf_compile_date_section(tokens, condition)
    if has_general:
        if has_digit or has_exp or has_at:
            return None
        gen_tokens = tuple((_NfToken('lit', t.text) if t.kind in ('comma', 'slash', 'dot', 'percent', 'lit_digit') else t for t in tokens))
        return _NfSection(kind='general', condition=condition, tokens=gen_tokens)
    if has_at:
        if has_digit or has_exp:
            return None
        text_tokens = tuple((_NfToken('lit', t.text) if t.kind in ('comma', 'slash', 'dot', 'percent', 'lit_digit') else t for t in tokens))
        return _NfSection(kind='text', condition=condition, tokens=text_tokens)
    if has_digit:
        if has_exp:
            exp_indices = [i for i, t in enumerate(tokens) if t.kind == 'exp']
            if len(exp_indices) != 1:
                return None
            exp_idx = exp_indices[0]
            mantissa = _nf_compile_numeric_spec(tokens[:exp_idx], allow_dot=True)
            exponent = _nf_compile_numeric_spec(tokens[exp_idx + 1:], allow_dot=False)
            if mantissa is None or exponent is None or exponent.int_placeholder_count == 0 or (mantissa.int_placeholder_count == 0 and mantissa.frac_placeholder_count == 0):
                return None
            return _NfSection(kind='sci', condition=condition, numeric=mantissa, exp_numeric=exponent, exp_always_plus=tokens[exp_idx].text == 'E+')
        frac_sec = _nf_try_compile_fraction(tokens, condition)
        if frac_sec is not None:
            return frac_sec
        num_spec = _nf_compile_numeric_spec(tokens, allow_dot=True)
        if num_spec is None:
            return None
        return _NfSection(kind='fixed', condition=condition, numeric=num_spec)
    if has_exp:
        return None
    lit_tokens = tuple((_NfToken('lit', t.text) for t in tokens))
    return _NfSection(kind='literal', condition=condition, tokens=lit_tokens)

@lru_cache(maxsize=256)
def _nf_parse_format(fmt: str) -> tuple[_NfSection, ...] | None:
    """Parse and cache an Excel custom format string into 1..4 sections."""
    raw_sections = _nf_split_sections(fmt)
    if raw_sections is None:
        return None
    compiled: list[_NfSection] = []
    cond_count = 0
    for raw in raw_sections:
        sec = _nf_compile_section(raw)
        if sec is None:
            return None
        if sec.condition is not None:
            cond_count += 1
        compiled.append(sec)
    if cond_count > 2:
        return None
    return tuple(compiled)

def _parse_countif_criteria(criteria: str) -> tuple[str | None, str]:
    s = criteria.strip()
    for op in ('>=', '<=', '<>', '>', '<', '='):
        if s.startswith(op):
            return (op, s[len(op):].strip())
    return (None, s)

def _reject_combined_intervals(domain: Mapping[str, Any]) -> None:
    """Reject a domain that declares both integer and real intervals."""
    if 'between' in domain and 'real_between' in domain:
        raise ValueError('union domain cannot combine between and real_between constraints')

def _round_decimal(number: float, digits: int, rounding: str) -> float:
    """Round `number` to `digits` places after Excel 15-significant-digit normalization."""
    normalized = Decimal(format(number, '.15g'))
    if not normalized.is_finite() or digits > 308:
        return number
    if digits < -308:
        return 0.0
    factor = Decimal(10) ** digits
    shifted = normalized * factor
    result = float(shifted.to_integral_value(rounding=rounding) / factor)
    return 0.0 if result == 0.0 else result

def _same_workbook_needle(stored: object, cell: object) -> bool:
    """Return whether `cell` is the authored workbook needle `stored`.

    Excel often caches a whole number as `int` when the map stored `float`.
    `True` is not `1`.
    """
    if isinstance(stored, bool) or isinstance(cell, bool):
        return type(stored) is type(cell) and stored == cell
    if isinstance(stored, int | float) and isinstance(cell, int | float):
        return stored == cell
    return stored == cell

def _try_import_numpy() -> ModuleType | None:
    try:
        return import_module('numpy')
    except ImportError:
        return None

def _value_in_single_arm(value: object, domain: Mapping[str, Any]) -> bool:
    """Return whether `value` matches one enum or interval arm."""
    if 'enum' in domain:
        return _enum_contains(value, domain['enum'])
    if 'between' in domain:
        if not _is_between_int(value):
            return False
        return _in_closed_bounds(value, domain['between'])
    if 'real_between' in domain:
        if not _is_real_number(value):
            return False
        return _in_closed_bounds(value, domain['real_between'])
    return True

def _value_in_measure_domain(value: object, domain: Mapping[str, Any]) -> bool:
    """Return whether `value` is inside a measure domain declaration.

    A union matches when any arm matches. A type that an interval arm rejects
    can still match the enum arm.
    """
    if _is_union_measure_domain(domain):
        return any((_value_in_single_arm(value, {key: domain[key]}) for key in ('enum', 'between', 'real_between') if key in domain))
    return _value_in_single_arm(value, domain)

def _reject_out_of_domain(value: object, domain: Mapping[str, Any], *, label: str) -> None:
    """Raise `ValueError` when a non-null `value` is outside `domain`."""
    _reject_combined_intervals(domain)
    if value is None:
        return
    if not _is_union_measure_domain(domain):
        if 'between' in domain and (not _is_between_int(value)):
            raise ValueError(f'{label} has type {type(value).__name__}; between requires int')
        if 'real_between' in domain and (not _is_real_number(value)):
            raise ValueError(f'{label} has type {type(value).__name__}; real_between requires int or float')
    if not _value_in_measure_domain(value, domain):
        raise ValueError(f'{label} out of domain: {value!r} not in {_format_measure_domain(domain)}')

def _vector_of(grid: Grid) -> Grid | None:
    if grid.nrows == 1 or grid.ncols == 1:
        return grid
    return None

def _whole_grid_value(grid: Grid) -> object:
    """Return the single cell of a 1x1 grid, else the full grid array."""
    if grid.nrows == 1 and grid.ncols == 1:
        return grid.at(0, 0)
    return grid.as_array()

def apply_input_value_map(value: object, mapping: Mapping[Any, Any], *, series_id: str) -> object:
    """Rewrite a public scalar input to its workbook needle.

    Args:
        value: Caller-facing measure (`input.value_map` key).
        mapping: Public value to workbook cell value.
        series_id: Binding series id used in the error message.

    Returns:
        The mapped workbook value.

    Raises:
        ValueError: When `value` is not a key of `mapping`.
    """
    try:
        return mapping[value]
    except (KeyError, TypeError):
        keys = ', '.join((repr(key) for key in sorted(mapping, key=repr)))
        raise ValueError(f'{series_id} value {value!r} is not in value_map; expected one of {{{keys}}}') from None

def coerce_input_measure(value: V, dtype: str, *, series_id: str, enum: object | None=None) -> V:
    """Rewrite a public compute input using setter dtype rules.

    `int` becomes `float` when `dtype` is `float`, and empty string `""` becomes
    `None` when `dtype` is numeric (`float`, `int`, or `number`) so empty-string
    workbook cells behave like blanks on numeric inputs. Sequences and tensors
    are rewritten memberwise. Other measure values (non-empty `str` values,
    bools, `None`) pass through. `float` is never narrowed to `int`.

    When `enum` is provided, members are returned unchanged (including `""` when
    declared as an enum member). A value that is not a member is coerced, then
    the domain check can still accept it through the interval or through an enum
    member of the coerced type.

    Args:
        value: One measure, a catalog-order sequence, or a named tensor.
        dtype: Binding measure dtype (`float`, `int`, `number`, ...).
        series_id: Binding series id; reserved for type-error messages.
        enum: Optional enum members that keep the caller's runtime value and type.

    Returns:
        The value in the same shape and container type, possibly after safe
        `int` -> `float` or numeric `""` -> `None` coercion of its members.
    """
    return cast(V, _coerce_measure(value, dtype, enum))

def compare_numbers(left: float, right: float) -> int:
    """Compare two floats using Excel's 15-significant-digit precision.

    Values that differ only in binary rounding residue beyond 15 significant
    digits compare equal (`0`). Exact equality and pairs outside the 15-digit
    relative envelope skip string formatting.
    """
    if left == right:
        return 0
    diff = abs(left - right)
    scale = abs(left) if abs(left) >= abs(right) else abs(right)
    if diff < SIG15_REL_GUARD * scale and format(left, '.15g') == format(right, '.15g'):
        return 0
    return -1 if left < right else 1

def datetime_to_excel_serial(value: datetime) -> float:
    """Convert a `datetime` to an Excel 1900-system serial number.

    Follows Excel's Lotus 1-2-3 leap-year convention: `1900-01-01` -> `1.0`,
    `1900-02-28` -> `59.0`, `1900-03-01` -> `61.0` (serial `60` is Excel's
    fictitious `1900-02-29`). Pre-`1900-01-01` values return strictly negative
    serials relative to `1900-01-01` so date functions reject them with `#NUM!`.
    Timezone info, if present, is stripped without shifting wall time.
    """
    naive = value.replace(tzinfo=None) if value.tzinfo is not None else value
    if naive < _EXCEL_MIN_DATE:
        delta = naive - _EXCEL_MIN_DATE
        return delta.days + (delta.seconds + delta.microseconds / 1000000) / 86400.0
    delta = naive - _EXCEL_EPOCH
    days = delta.days - 1 if naive < _EXCEL_LOTUS_CUTOFF else delta.days
    return days + (delta.seconds + delta.microseconds / 1000000) / 86400.0

def _try_parse_iso_date_serial(text: str) -> float | None:
    stripped = text.strip()
    if not stripped:
        return None
    try:
        if 'T' in stripped or ' ' in stripped:
            parsed = datetime.fromisoformat(stripped.replace('Z', '+00:00'))
            if parsed.tzinfo is not None:
                parsed = parsed.replace(tzinfo=None)
        else:
            parsed = datetime.combine(date.fromisoformat(stripped), datetime.min.time())
        if parsed < _EXCEL_MIN_DATE:
            return None
        return datetime_to_excel_serial(parsed)
    except ValueError:
        return None

def excel_casefold(value: str) -> str:
    return value.casefold()

def _criteria_orders(cell_value: CellValue, op: str, target: float | bool | str) -> bool:
    """Ordering criterion (`<`, `>`, `<=`, `>=`); never compares across types."""
    if isinstance(target, str):
        if not isinstance(cell_value, str):
            return False
        left_text, right_text = (excel_casefold(cell_value), excel_casefold(target))
        cmp = (left_text > right_text) - (left_text < right_text)
    elif isinstance(target, bool):
        if not isinstance(cell_value, bool):
            return False
        cmp = int(cell_value) - int(target)
    else:
        if isinstance(cell_value, bool) or not isinstance(cell_value, numbers.Real):
            return False
        cmp = compare_numbers(float(cell_value), float(target))
    if op == '>':
        return cmp > 0
    if op == '<':
        return cmp < 0
    if op == '>=':
        return cmp >= 0
    return cmp <= 0

def format_general_number(value: float | int) -> str:
    """Format a number as Excel's General format does when converting to text.

    The value keeps 15 significant digits (trailing zeros trimmed). Fixed-point
    notation is used while it fits in 20 characters (sign excluded); longer
    values switch to scientific notation with at least two exponent digits
    (`1E+20`, `1.2345678901E-09`).
    """
    f = float(value)
    if f == 0 or f != f or f in (float('inf'), float('-inf')):
        return '0' if f == 0 else str(f)
    mantissa, exponent_text = f'{abs(f):.14e}'.split('e')
    exponent = int(exponent_text)
    digits = mantissa.replace('.', '').rstrip('0') or '0'
    if exponent >= 0:
        if len(digits) <= exponent + 1:
            fixed = digits + '0' * (exponent + 1 - len(digits))
        else:
            fixed = f'{digits[:exponent + 1]}.{digits[exponent + 1:]}'
    else:
        fixed = f"0.{'0' * (-exponent - 1)}{digits}"
    if len(fixed) <= 20:
        text = fixed
    else:
        fraction = f'.{digits[1:]}' if len(digits) > 1 else ''
        sign = '+' if exponent >= 0 else '-'
        text = f'{digits[0]}{fraction}E{sign}{abs(exponent):02d}'
    return f'-{text}' if f < 0 else text

def _nf_format_section_for_number(sec: _NfSection, value: float, *, auto_minus: bool) -> str | CoreXlError:
    """Render *value* using a single compiled section."""
    if sec.kind == 'empty':
        return ''
    if sec.kind == 'date':
        assert sec.date_spec is not None
        return _nf_format_date(value, sec.date_spec)
    if sec.kind == 'general':
        gen = format_general_number(abs(value) if value < 0 else value)
        body = ''.join((gen if t.kind == 'general' else t.text for t in sec.tokens))
        return f'-{body}' if auto_minus and value != 0 else body
    if sec.kind == 'text':
        gen = format_general_number(value)
        return ''.join((gen if t.kind == 'at' else t.text for t in sec.tokens))
    if sec.kind == 'literal':
        body = ''.join((t.text for t in sec.tokens))
        return f'-{body}' if auto_minus and value != 0 else body
    abs_dec = Decimal(f'{abs(value):.15g}')
    if sec.kind == 'fixed':
        assert sec.numeric is not None
        body, is_zero = _nf_format_fixed(abs_dec, sec.numeric)
    elif sec.kind == 'sci':
        assert sec.numeric is not None and sec.exp_numeric is not None
        body, is_zero = _nf_format_sci(abs_dec, sec.numeric, sec.exp_numeric, always_plus=sec.exp_always_plus)
    elif sec.kind == 'fraction':
        assert sec.fraction is not None
        body, is_zero = _nf_format_fraction(abs_dec, sec.fraction)
    else:
        return format_general_number(value)
    if auto_minus and (not is_zero):
        return f'-{body}'
    return body

def format_excel_text(value: float | str | bool, format_text: str) -> str | CoreXlError:
    """Format a coerced number, boolean, or non-numeric text value with an Excel format string.

    Args:
        value: A numeric value (`float`), boolean (`bool`), or non-numeric string (`str`).
        format_text: Excel custom number format code string.

    Returns:
        Formatted string, `XlError.NUM` for non-finite floats, or `XlError.VALUE`
        if `format_text` is syntactically invalid, no conditional section matches,
        or a date format is applied to an out-of-range serial number.
    """
    sections = _nf_parse_format(format_text)
    if sections is None:
        return CoreXlError.VALUE
    if isinstance(value, bool):
        return 'TRUE' if value else 'FALSE'
    numeric_sections, text_section = _nf_split_numeric_and_text_sections(sections)
    if isinstance(value, str):
        if text_section is not None:
            return _nf_format_section_for_text(text_section, value)
        return value
    num = float(value)
    if not math.isfinite(num):
        return CoreXlError.NUM
    selected = _nf_select_numeric_section(numeric_sections, num)
    if selected is None:
        return CoreXlError.VALUE
    sec, auto_minus = selected
    return _nf_format_section_for_number(sec, num, auto_minus=auto_minus)

def needs_quoting(sheet: str) -> bool:
    """Return True if a sheet name must be wrapped in single quotes in a formula."""
    return ' ' in sheet or '-' in sheet or "'" in sheet
np: ModuleType | None = _try_import_numpy()

def _materialize_grid(grid: Grid) -> Any:
    """Return the grid as a 2-D object ndarray, reusing an ndarray operand as-is.

    ndarray operands are already the buffer the array paths want, so they are
    only reshaped/cast when needed; `Range` and nested-list grids are walked
    once through ``Grid.at``.
    """
    assert np is not None
    array = grid.array
    if array is not None:
        arr = cast(Any, array)
        if arr.dtype != object:
            arr = arr.astype(object)
        if arr.ndim == 1:
            arr = arr.reshape(grid.nrows, grid.ncols)
        return arr
    return np.array([[grid.at(row0, col0) for col0 in range(grid.ncols)] for row0 in range(grid.nrows)], dtype=object)

def public_value_from_workbook(value: object, mapping: Mapping[Any, Any], *, series_id: str) -> object:
    """Return the public `input.value_map` key stored as `value` in a workbook.

    Args:
        value: Cached cell value from a workbook of this vintage.
        mapping: Public value to workbook needle.
        series_id: Binding series id used in the error message.

    Returns:
        The unique public key whose needle equals `value`.

    Raises:
        AmbiguousWorkbookNeedle: More than one public key stores `value`.
        ValueError: `value` is not a needle of `mapping`.
    """
    matches = [key for key, needle in mapping.items() if _same_workbook_needle(needle, value)]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        listed = ', '.join((repr(key) for key in matches))
        raise AmbiguousWorkbookNeedle(f'{series_id} workbook value {value!r} matches multiple value_map keys: {listed}')
    needles = ', '.join((repr(needle) for needle in mapping.values()))
    raise ValueError(f'{series_id} workbook value {value!r} is not a value_map needle; expected one of {{{needles}}}')

def quote_sheet_if_needed(sheet: str) -> str:
    """Return a sheet name quoted for formulas when quoting is required."""
    if not needs_quoting(sheet):
        return sheet
    return "'" + _escape_sheet_for_formula(sheet) + "'"

def format_cell_key(sheet: str, column: str, row: int) -> NormalizedAddress:
    """Format a (sheet, column_letters, row) triple into a canonical address."""
    return f'{quote_sheet_if_needed(sheet)}!{column}{row}'

@dataclass(frozen=True, slots=True)
class Range:
    """Rectangular lazy range with consumer-driven cell access.

    Coordinates passed to `cell`, `row`, `column`, and `view` are 1-based and
    relative to this range, matching Excel function arguments.
    """
    sheet: str
    start_row: int
    start_col: int
    end_row: int
    end_col: int
    _resolver: Callable[[str], FormulaValue] = field(repr=False, compare=False)
    _coord_resolver: Callable[[int, int], FormulaValue] | None = field(default=None, repr=False, compare=False)

    def __post_init__(self) -> None:
        """Validate the rectangular bounds."""
        if self.start_row < 1 or self.start_col < 1:
            raise ValueError('Range coordinates must be positive')
        if self.end_row < self.start_row or self.end_col < self.start_col:
            raise ValueError('Range end must be greater than or equal to start')

    @property
    def shape(self) -> tuple[int, int]:
        """The range shape as `(rows, columns)`."""
        return (self.end_row - self.start_row + 1, self.end_col - self.start_col + 1)

    def cell_addresses(self) -> Iterator[str]:
        """Yield row-major addresses without evaluating cells."""
        for row in range(self.start_row, self.end_row + 1):
            for col in range(self.start_col, self.end_col + 1):
                yield self._address(row, col)

    def cell(self, row: int, col: int) -> FormulaValue:
        """Return a single relative cell value without evaluating siblings.

        Args:
            row: 1-based row within the range.
            col: 1-based column within the range.

        Raises:
            IndexError: If `row` or `col` is outside the range.
            XlErrorException: If the resolved cell is an Excel error.
        """
        self._validate_relative_cell(row, col)
        value = self._resolve_at(self.start_row + row - 1, self.start_col + col - 1)
        return self._raise_if_error(value)

    def row(self, row: int) -> Range:
        """Return a lazy view for one relative row."""
        nrows, _ = self.shape
        if row < 1 or row > nrows:
            raise IndexError('Range row is out of bounds')
        absolute_row = self.start_row + row - 1
        return Range(self.sheet, absolute_row, self.start_col, absolute_row, self.end_col, self._resolver, _coord_resolver=self._coord_resolver)

    def column(self, col: int) -> Range:
        """Return a lazy view for one relative column."""
        _, ncols = self.shape
        if col < 1 or col > ncols:
            raise IndexError('Range column is out of bounds')
        absolute_col = self.start_col + col - 1
        return Range(self.sheet, self.start_row, absolute_col, self.end_row, absolute_col, self._resolver, _coord_resolver=self._coord_resolver)

    def view(self, row_start: int=1, row_end: int | None=None, col_start: int=1, col_end: int | None=None) -> Range:
        """Return a lazy rectangular subrange view using relative coordinates."""
        nrows, ncols = self.shape
        row_end = nrows if row_end is None else row_end
        col_end = ncols if col_end is None else col_end
        self._validate_relative_cell(row_start, col_start)
        self._validate_relative_cell(row_end, col_end)
        if row_end < row_start or col_end < col_start:
            raise ValueError('Range view end must be greater than or equal to start')
        return Range(self.sheet, self.start_row + row_start - 1, self.start_col + col_start - 1, self.start_row + row_end - 1, self.start_col + col_end - 1, self._resolver, _coord_resolver=self._coord_resolver)

    def value_at(self, row: int, col: int) -> FormulaValue:
        """Return a single relative cell value with errors as sentinels.

        Unlike `cell`, Excel errors surface as `XlError` sentinel values (raised
        `XlErrorException`s from the resolver are caught and converted). Range
        consumers that implement Excel skip semantics (lookup scans, criteria
        matching) use this accessor; `cell`/iteration raise instead.
        """
        self._validate_relative_cell(row, col)
        try:
            return self._resolve_at(self.start_row + row - 1, self.start_col + col - 1)
        except XlErrorException as exc:
            return exc.code

    def iter_raw(self) -> Iterator[FormulaValue]:
        """Yield raw values (error sentinels included) in row-major order."""
        nrows, ncols = self.shape
        for row in range(1, nrows + 1):
            for col in range(1, ncols + 1):
                yield self.value_at(row, col)

    def rows_raw(self) -> list[list[FormulaValue]]:
        """Materialize the range as nested row lists of raw values."""
        nrows, ncols = self.shape
        return [[self.value_at(r, c) for c in range(1, ncols + 1)] for r in range(1, nrows + 1)]

    def iter_values(self) -> Iterator[FormulaValue]:
        """Yield values in deterministic row-major order."""
        nrows, ncols = self.shape
        for row in range(1, nrows + 1):
            for col in range(1, ncols + 1):
                yield self.cell(row, col)

    def __iter__(self) -> Iterator[FormulaValue]:
        """Yield values in deterministic row-major order."""
        return self.iter_values()

    def _resolve_at(self, row: int, col: int) -> FormulaValue:
        if self._coord_resolver is not None:
            return self._coord_resolver(row, col)
        return self._resolver(self._address(row, col))

    def _address(self, row: int, col: int) -> str:
        col_letter = _column_letter(col)
        return format_cell_key(self.sheet, col_letter, row)

    def _validate_relative_cell(self, row: int, col: int) -> None:
        nrows, ncols = self.shape
        if row < 1 or row > nrows or col < 1 or (col > ncols):
            raise IndexError('Range cell is out of bounds')

    @staticmethod
    def _raise_if_error(value: FormulaValue) -> FormulaValue:
        if isinstance(value, CoreXlError):
            raise XlErrorException(value)
        return value

def _resolve_scalar(value_fn: Callable[[], CellValue]) -> CellValue:
    """Evaluate a thunk, resolving 1x1 range views to their single cell value."""
    value = value_fn()
    if isinstance(value, Range) and value.shape == (1, 1):
        return cast('CellValue', value.cell(1, 1))
    return value

def format_key(sheet: str, cell: str) -> NormalizedAddress:
    """Format a sheet and A1 cell coordinate into a canonical address string."""
    return f'{quote_sheet_if_needed(sheet)}!{cell}'

@dataclass(frozen=True, slots=True)
class ExcelRange:
    """Rectangular worksheet reference geometry for evaluator and export."""
    sheet: str
    start_row: int
    start_col: int
    end_row: int
    end_col: int

    @property
    def shape(self) -> tuple[int, int]:
        """The reference shape as `(rows, columns)`."""
        return (self.end_row - self.start_row + 1, self.end_col - self.start_col + 1)

    def cell_addresses(self) -> Iterator[str]:
        """Yield row-major sheet-qualified addresses without evaluating cells."""
        for r in range(self.start_row, self.end_row + 1):
            for c in range(self.start_col, self.end_col + 1):
                col = _column_letter(c)
                yield format_key(self.sheet, f'{col}{r}')
CellValue: TypeAlias = float | int | str | bool | CoreXlError | ExcelRange | None
NestedGrid: TypeAlias = list[list[CellValue]]
FormulaValue: TypeAlias = CellValue | NestedGrid

def _as_nested_rows_from_ndarray(value: object) -> list[list[CellValue]] | None:
    """Convert an ndarray-like value to nested lists without importing NumPy.

    Duck-types via ``ndim`` / ``tolist`` so the grid module stays import-light
    for standalone exports that must remain NumPy-free.
    """
    ndim = getattr(value, 'ndim', None)
    tolist = getattr(value, 'tolist', None)
    if not isinstance(ndim, int) or not callable(tolist):
        return None
    if ndim == 0:
        return None
    raw = tolist()
    if not isinstance(raw, list):
        return None
    if ndim == 1:
        return [[cast(CellValue, cell)] for cell in raw]
    return cast('list[list[CellValue]]', raw)

class Grid:
    """Positional raw-value access over a lazy `Range`, ndarray, or nested-list array."""
    __slots__ = ('nrows', 'ncols', '_range', '_rows', '_array')

    def __init__(self, nrows: int, ncols: int, rng: Range | None, rows: list[list[CellValue]] | None, array: object=None) -> None:
        self.nrows = nrows
        self.ncols = ncols
        self._range = rng
        self._rows = rows
        self._array = array

    @staticmethod
    def wrap(value: object) -> Grid | None:
        """Wrap a range/array value; return `None` for scalar values.

        ndarray operands are kept as-is: consumers that want the buffer read
        `array`, and positional consumers pay for nested rows only on first use.
        """
        if isinstance(value, Range):
            nrows, ncols = value.shape
            return Grid(nrows, ncols, value, None)
        ndarray_shape = _ndarray_grid_shape(value)
        if ndarray_shape is not None:
            nrows, ncols = ndarray_shape
            if nrows == 0:
                return Grid(1, 1, None, [[None]])
            return Grid(nrows, ncols, None, None, value)
        ndarray_rows = _as_nested_rows_from_ndarray(value)
        if ndarray_rows is not None:
            return Grid._from_rows(ndarray_rows)
        if isinstance(value, (list, tuple)):
            return Grid._from_rows([list(row) if isinstance(row, (list, tuple)) else [row] for row in cast('list[CellValue]', value)])
        return None

    @staticmethod
    def _from_rows(rows: list[list[CellValue]]) -> Grid:
        """Wrap nested rows, standing in a single blank cell for an empty array."""
        if not rows:
            rows = [[None]]
        return Grid(len(rows), len(rows[0]), None, rows)

    @property
    def array(self) -> object:
        """The backing ndarray for ndarray operands, else `None`.

        Array consumers (vectorized operator fast paths) use this to skip the
        nested-list round trip; everything else goes through `at`.
        """
        return self._array

    def _nested_rows(self) -> list[list[CellValue]]:
        """Materialize (and cache) nested rows for positional access."""
        rows = self._rows
        if rows is None:
            rows = _as_nested_rows_from_ndarray(self._array)
            assert rows is not None
            self._rows = rows
        return rows

    def at(self, row0: int, col0: int) -> Scalar:
        """Return the raw value at a 0-based position (error sentinels included)."""
        if self._range is not None:
            return cast(Scalar, self._range.value_at(row0 + 1, col0 + 1))
        return cast(Scalar, self._nested_rows()[row0][col0])

    def at_flat(self, index0: int) -> Scalar:
        """Return the raw value at a 0-based row-major flat index."""
        row0, col0 = divmod(index0, self.ncols)
        return self.at(row0, col0)

    @property
    def size(self) -> int:
        """Total cell count."""
        return self.nrows * self.ncols

    def iter_raw(self) -> Iterator[Scalar]:
        """Yield raw values (error sentinels included) in row-major order."""
        for row0 in range(self.nrows):
            for col0 in range(self.ncols):
                yield self.at(row0, col0)

    def row_slice(self, row0: int) -> Range | list[list[CellValue]]:
        """Return one row as a lazy view (`Range` input) or nested list."""
        if self._range is not None:
            return self._range.row(row0 + 1)
        return [list(self._nested_rows()[row0])]

    def col_slice(self, col0: int) -> Range | list[list[CellValue]]:
        """Return one column as a lazy view (`Range` input) or nested list."""
        if self._range is not None:
            return self._range.column(col0 + 1)
        return [[row[col0]] for row in self._nested_rows()]

    def as_array(self) -> Range | list[list[CellValue]]:
        """Return the full grid as a lazy `Range` or nested-list copy."""
        if self._range is not None:
            return self._range
        return [list(row) for row in self._nested_rows()]

def _as_cell_result(value: object) -> FormulaValue:
    """Normalize operator results to ``FormulaValue`` (nested lists, not ndarrays)."""
    rows = _as_nested_rows_from_ndarray(value)
    if rows is not None:
        return rows
    return cast(FormulaValue, value)

def _as_grid(value: CellValue) -> Grid:
    """Wrap a range/array argument, treating a scalar as a 1x1 grid."""
    grid = Grid.wrap(value)
    return grid if grid is not None else Grid(1, 1, None, [[value]])

def _as_scalar(value: object) -> Scalar:
    if isinstance(value, (Range, list, tuple)):
        return CoreXlError.VALUE
    if Grid.wrap(value) is not None:
        return CoreXlError.VALUE
    return cast(Scalar, value)

def _broadcast_grids(left: object, right: object) -> tuple[Grid, Grid] | None | CoreXlError:
    """Wrap array operands as aligned grids; `None` when both operands are scalar.

    Named distinctly from ``operators._broadcast_pair`` so flattened export
    embeddings do not collide on the private helper name.
    """
    left_grid = Grid.wrap(left)
    right_grid = Grid.wrap(right)
    if left_grid is None and right_grid is None:
        return None
    if left_grid is not None and right_grid is not None:
        if (left_grid.nrows, left_grid.ncols) != (right_grid.nrows, right_grid.ncols):
            return CoreXlError.VALUE
        return (left_grid, right_grid)
    if left_grid is not None:
        scalar_right = Grid.wrap([[right] * left_grid.ncols for _ in range(left_grid.nrows)])
        assert scalar_right is not None
        return (left_grid, scalar_right)
    assert right_grid is not None
    scalar_left = Grid.wrap([[left] * right_grid.ncols for _ in range(right_grid.nrows)])
    assert scalar_left is not None
    return (scalar_left, right_grid)

def _coerce_grid(value: object) -> Grid | CoreXlError | None:
    """Wrap array-like values; return `None` for scalars, errors as-is."""
    if isinstance(value, CoreXlError):
        return value
    return Grid.wrap(value)

def _is_ndarray_like(value: object) -> bool:
    """Duck-type NumPy ndarrays without importing NumPy.

    Fast-path materialization buffers expose ``ndim`` / ``flat`` / ``tolist``.
    Matches `Grid.wrap` / `_as_nested_rows_from_ndarray` so coercions stay
    import-light for NumPy-free installs and exports.
    """
    if _as_nested_rows_from_ndarray(value) is not None:
        return True
    ndim = getattr(value, 'ndim', None)
    return isinstance(ndim, int) and ndim >= 1 and hasattr(value, 'flat')

def _iter_arg_cells(value: CellValue) -> Iterator[CellValue]:
    """Yield cells from a range/array arg without raising on error sentinels.

    Prefer this over `flatten` for criteria consumers (`COUNTIF` / `AVERAGEIF`)
    so embedded exports still skip Excel error cells when `export_runtime.values.flatten`
    raises at the shared `flatten` name.
    """
    grid = Grid.wrap(value)
    if grid is not None:
        for cell in grid.iter_raw():
            yield cast(CellValue, cell)
        return
    yield value

def _iter_logical_cells(arg: CellValue) -> Iterator[CellValue]:
    """Yield scalar cells from a range/array argument in row-major order."""
    grid = Grid.wrap(arg)
    if grid is not None:
        for cell in grid.iter_raw():
            yield cast(CellValue, cell)
        return
    yield arg

def _raise_if_error(value: object) -> CellValue:
    """Raise a scalar error without inspecting members of a range or array."""
    if isinstance(value, CoreXlError):
        raise XlErrorException(value)
    return cast(CellValue, value)

def as_scalar(value: object) -> Scalar:
    """Collapse range/array values to `#VALUE!` for scalar coercion contexts.

    Lazy `Range`, unbound `ExcelRange`, and nested lists are not valid scalar
    operands. Materialized ndarray buffers (fast-path internals) also collapse
    to `#VALUE!`. Does not evaluate cells inside a `Range`.

    Cells of an exact plain scalar type return immediately: `_is_ndarray_like`
    probes several attributes that miss on every ordinary cell, and `to_number`
    / `to_string` call this once per cell in the per-cell loops.
    """
    if type(value) in _PLAIN_SCALAR_TYPES:
        return cast('float | int | str | bool | None', value)
    if isinstance(value, (Range, ExcelRange, list, tuple)) or _is_ndarray_like(value):
        return CoreXlError.VALUE
    return cast(Scalar, value)

def flatten(*args: object) -> Iterator[FormulaValue]:
    """Flatten nested lists, lazy `Range` values, and ndarray buffers in row-major order.

    Full-scan reductions (`SUM`, `COUNTIF`, …) and generic-function error
    prechecks (`get_error`) use this helper to walk multi-cell args. Selective
    consumers (`INDEX`, `MATCH`, lookups) skip `get_error` so they are not
    forced to evaluate sibling cells. Ndarray inputs are supported only for
    fast-path materialization buffers, not as persisted `CellValue` results.
    """
    for arg in args:
        if _is_ndarray_like(arg):
            flat = getattr(arg, 'flat', None)
            if flat is not None:
                yield from (cast('FormulaValue', v) for v in flat)
            else:
                rows = _as_nested_rows_from_ndarray(arg)
                assert rows is not None
                yield from flatten(*rows)
            continue
        if isinstance(arg, Range):
            yield from arg.iter_raw()
            continue
        if isinstance(arg, (list, tuple)):
            yield from flatten(*arg)
            continue
        yield cast('CellValue', arg)

def raise_if_sentinel_float(value: float | CoreXlError) -> float:
    """Return a float result or raise ``XlErrorException`` for an error sentinel."""
    if isinstance(value, CoreXlError):
        raise XlErrorException(value)
    return value

def raise_if_sentinel_int(value: int | CoreXlError) -> int:
    """Return an integer result or raise ``XlErrorException`` for an error sentinel."""
    if isinstance(value, CoreXlError):
        raise XlErrorException(value)
    return value

def raise_if_sentinel_str(value: str | CoreXlError) -> str:
    """Return a string result or raise ``XlErrorException`` for an error sentinel."""
    if isinstance(value, CoreXlError):
        raise XlErrorException(value)
    return value

def require_input_domain(value: object, domain: Mapping[str, Any], *, series_id: str) -> None:
    """Reject a scalar or sequence argument outside `input.domain`.

    Args:
        value: One measure, or a catalog-order sequence of measures.
        domain: Normalized `enum` / `between` / `real_between` declaration.
            A mapping with `enum` and exactly one interval is a union: a value
            matches when it is an enum member or lies in the interval.
        series_id: Binding series id used in the error message.

    Raises:
        ValueError: When `domain` combines `between` and `real_between`, when
            any non-`None` member is outside `domain`, or when a value has a
            type the domain kind does not accept (`between` requires `int`).
            Union mismatches name the whole domain, not the first failing arm.
    """
    _reject_combined_intervals(domain)
    if _is_measure_sequence(value):
        for index, member in enumerate(value):
            _reject_out_of_domain(member, domain, label=f'{series_id}[{index}]')
        return
    _reject_out_of_domain(value, domain, label=series_id)

def snap_close_to_zero(result: float, reference: float) -> float:
    """Snap floating-point cancellation residue to exact 0.0 (Excel KB 78113).

    When an eligible addition or subtraction (top-level unparenthesized `+`/`-`
    or the final numeric addition in `SUM`/`AVERAGE`) leaves a non-zero residue
    whose binary exponent is at least 50 below the prior operand's binary
    exponent, Excel replaces the residue with exact `0.0`.
    """
    if result == 0.0:
        return 0.0
    if reference == 0.0 or not math.isfinite(result) or (not math.isfinite(reference)):
        return result
    if math.frexp(reference)[1] - math.frexp(result)[1] >= _SNAP_TO_ZERO_EXPONENT_GAP:
        return 0.0
    return result

def apply_arithmetic(op: str, ln: float, rn: float, *, snap_near_zero: bool=False) -> float | CoreXlError:
    """Apply an Excel arithmetic operator to two coerced numbers."""
    if op == '+':
        result = ln + rn
        return snap_close_to_zero(result, ln) if snap_near_zero else result
    if op == '-':
        result = ln - rn
        return snap_close_to_zero(result, ln) if snap_near_zero else result
    if op == '*':
        return ln * rn
    if op == '/':
        if rn == 0:
            return CoreXlError.DIV
        return ln / rn
    if op == '^':
        try:
            value = ln ** rn
        except (ValueError, OverflowError):
            return CoreXlError.NUM
        if isinstance(value, complex):
            return CoreXlError.NUM
        return value
    raise ValueError(f'Unknown arithmetic operator: {op}')

def to_bool(value: FormulaValue) -> bool | CoreXlError:
    scalar = as_scalar(value)
    if isinstance(scalar, CoreXlError):
        return scalar
    value = cast(CellValue, scalar)
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return float(value) != 0.0
    if isinstance(value, str):
        s = value.strip().upper()
        if s == '':
            return False
        if s == 'TRUE':
            return True
        if s == 'FALSE':
            return False
        return CoreXlError.VALUE
    return CoreXlError.VALUE

def _consume_logical_cells(args: tuple[CellValue, ...], *, any_true: bool) -> bool | CoreXlError:
    """Walk logical cells across arguments with Excel AND/OR semantics.

    Excel inspects every cell: the first error wins even after the deciding
    value (`OR(TRUE, 1/0)` is `#DIV/0!`). Blanks and text that is not a
    logical are skipped; with no logical values left the result is `#VALUE!`.
    `any_true` selects OR (any TRUE) rather than AND (all TRUE).
    """
    found_logical = False
    decided = False
    for arg in args:
        for cell in _iter_logical_cells(arg):
            if cell is None:
                continue
            if isinstance(cell, CoreXlError):
                return cell
            b = to_bool(cell)
            if isinstance(b, CoreXlError):
                if isinstance(cell, str):
                    continue
                return b
            found_logical = True
            if b is any_true:
                decided = True
    if not found_logical:
        return CoreXlError.VALUE
    return decided if any_true else not decided

def logical_and(*args: CellValue) -> bool | CoreXlError:
    """Return logical AND across scalar and range arguments."""
    return _consume_logical_cells(args, any_true=False)

def logical_if(cond: object, then_value: object, else_value: object=False) -> object:
    """Return `then_value` or `else_value` under Excel `IF` semantics.

    A scalar condition picks one branch. When any operand is a range or nested
    array, selection is element-wise: scalars broadcast, and mixed array shapes
    return `#VALUE!`. An omitted else is `FALSE`.
    """
    cond_grid = Grid.wrap(cond)
    then_grid = Grid.wrap(then_value)
    else_grid = Grid.wrap(else_value)
    if cond_grid is None and then_grid is None and (else_grid is None):
        flag = to_bool(cast(CellValue, cond))
        if isinstance(flag, CoreXlError):
            return flag
        return then_value if flag else else_value
    grids = [grid for grid in (cond_grid, then_grid, else_grid) if grid is not None]
    nrows, ncols = (grids[0].nrows, grids[0].ncols)
    if any((grid.nrows != nrows or grid.ncols != ncols for grid in grids[1:])):
        return CoreXlError.VALUE

    def _at(grid: Grid | None, scalar: object, row: int, col: int) -> object:
        if grid is None:
            return scalar
        return grid.at(row, col)
    result: list[list[CellValue]] = []
    for row in range(nrows):
        out_row: list[CellValue] = []
        for col in range(ncols):
            flag = to_bool(cast(CellValue, _at(cond_grid, cond, row, col)))
            if isinstance(flag, CoreXlError):
                out_row.append(flag)
            elif flag:
                out_row.append(cast(CellValue, _at(then_grid, then_value, row, col)))
            else:
                out_row.append(cast(CellValue, _at(else_grid, else_value, row, col)))
        result.append(out_row)
    return result

def logical_not(arg: CellValue) -> bool | CoreXlError:
    """Return logical NOT of an argument."""
    b = to_bool(arg)
    if isinstance(b, CoreXlError):
        return b
    return not b

def logical_or(*args: CellValue) -> bool | CoreXlError:
    """Return logical OR across scalar and range arguments."""
    return _consume_logical_cells(args, any_true=True)

def to_string(value: FormulaValue) -> str:
    scalar = as_scalar(value)
    if isinstance(scalar, CoreXlError):
        return scalar.value
    value = cast(CellValue, scalar)
    if value is None:
        return ''
    if isinstance(value, bool):
        return 'TRUE' if value else 'FALSE'
    if isinstance(value, (int, float)):
        return format_general_number(float(value))
    if isinstance(value, str):
        return value
    return str(value)

def concat_scalars(left: CellValue, right: CellValue) -> str:
    return to_string(left) + to_string(right)

def _concat_scalars(left: CellValue, right: CellValue) -> str:
    return concat_scalars(left, right)

def concatenate_cells(*args: CellValue) -> str | CoreXlError:
    """Concatenate text values."""
    parts: list[str] = []
    for a in args:
        if isinstance(a, CoreXlError):
            return a
        scalar = as_scalar(a)
        if isinstance(scalar, CoreXlError):
            return scalar
        parts.append(to_string(cast(CellValue, scalar)))
    return ''.join(parts)

def len_text(text: CellValue) -> int | CoreXlError:
    """Return the character length of text (Excel `LEN`)."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    return len(to_string(cast(CellValue, scalar)))

def lower_text(text: CellValue) -> str | CoreXlError:
    """Return lowercase text."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    return to_string(cast(CellValue, scalar)).lower()

def map_concat(left: object, right: object) -> object:
    """Element-wise string concatenation over scalar or broadcast array operands."""
    pair = _broadcast_grids(left, right)
    if isinstance(pair, CoreXlError):
        return pair
    if pair is None:
        if isinstance(left, CoreXlError):
            return left
        if isinstance(right, CoreXlError):
            return right
        return concat_scalars(cast(CellValue, left), cast(CellValue, right))
    arr_left, arr_right = pair
    result: list[list[CellValue]] = []
    for row0 in range(arr_left.nrows):
        out_row: list[CellValue] = []
        for col0 in range(arr_left.ncols):
            lv = arr_left.at(row0, col0)
            rv = arr_right.at(row0, col0)
            out_row.append(concat_scalars(cast(CellValue, lv), cast(CellValue, rv)))
        result.append(out_row)
    return result

def reference_concat_array(arr_left: Any, arr_right: Any) -> Any:
    """Element-wise string concatenation over broadcast object ndarrays."""
    import numpy as np
    result = np.empty(arr_left.shape, dtype=object)
    for indices in np.ndindex(arr_left.shape):
        result[indices] = concat_scalars(arr_left[indices], arr_right[indices])
    return result

def trim_text(text: CellValue) -> str | CoreXlError:
    """Remove leading, trailing, and repeated ASCII spaces (Excel `TRIM`)."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    s = to_string(cast(CellValue, scalar))
    return ' '.join((part for part in s.split(' ') if part))

def try_coerce_string_to_float(text: str) -> float | None:
    """Parse one Excel numeric string; empty/whitespace text fails (`None`)."""
    stripped = text.strip()
    if stripped == '':
        return None
    try:
        return float(stripped)
    except ValueError:
        return _try_parse_iso_date_serial(stripped)

def _criteria_operand(text: str) -> float | bool | str:
    """Type a criteria operand: a number, a logical (`TRUE`/`FALSE`), else text."""
    number = try_coerce_string_to_float(text)
    if number is not None:
        return number
    upper = text.upper()
    if upper in ('TRUE', 'FALSE'):
        return upper == 'TRUE'
    return text

def to_number(value: FormulaValue) -> float | CoreXlError:
    scalar = as_scalar(value)
    if isinstance(scalar, CoreXlError):
        return scalar
    value = cast(CellValue, scalar)
    if value is None:
        return 0.0
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, datetime):
        return datetime_to_excel_serial(value)
    if isinstance(value, date):
        return datetime_to_excel_serial(datetime.combine(value, datetime.min.time()))
    if isinstance(value, time):
        return (value.hour * 3600 + value.minute * 60 + value.second + value.microsecond / 1000000) / 86400.0
    if isinstance(value, str):
        number = try_coerce_string_to_float(value)
        if number is None:
            return CoreXlError.VALUE
        return number
    return CoreXlError.VALUE

def _apply_arithmetic_cell(op: str, left: Scalar, right: Scalar, *, snap_near_zero: bool=False) -> CellValue:
    if isinstance(left, CoreXlError):
        return left
    if isinstance(right, CoreXlError):
        return right
    ln = to_number(cast(CellValue, left))
    rn = to_number(cast(CellValue, right))
    if isinstance(ln, CoreXlError):
        return ln
    if isinstance(rn, CoreXlError):
        return rn
    return apply_arithmetic(op, ln, rn, snap_near_zero=snap_near_zero)

def _iter_aggregate_numbers(*args: CellValue) -> Iterator[float | CoreXlError]:
    """Yield numbers for SUM/AVERAGE/MIN/MAX/NPV/STDEV with Excel arg semantics.

    Range/array arguments keep only numeric cells: blanks, text, and booleans
    are skipped; `XlError` values propagate. Direct scalar arguments coerce via
    `to_number` (so `SUM(1, "2", TRUE)` is 4).
    """
    for arg in args:
        grid = Grid.wrap(arg)
        if grid is not None:
            for cell in grid.iter_raw():
                if isinstance(cell, CoreXlError):
                    yield cell
                    return
                if cell is None or isinstance(cell, (bool, str)):
                    continue
                if isinstance(cell, numbers.Real):
                    yield float(cell)
            continue
        number = to_number(arg)
        if isinstance(number, CoreXlError):
            yield number
            return
        yield float(number)

def _serial_to_ymd(serial_number: object) -> tuple[int, int, int] | CoreXlError:
    """Resolve an Excel date serial (or date/datetime/time via `to_number`) to `(year, month, day)`.

    Matches Excel's 1900 date system:
    - `0 <= serial < 1` (including blank `None`, `False`, and `datetime.time`) maps to `(1900, 1, 0)`.
    - `1 <= int(serial) <= 59` maps to `1900-01-01` .. `1900-02-28`.
    - `int(serial) == 60` maps to `(1900, 2, 29)` (Lotus 1-2-3 leap day).
    - `61 <= int(serial) <= 2958465` maps to `1900-03-01` .. `9999-12-31`.
    - Negative, non-finite, or `> 2958465` serials return `XlError.NUM`.
    - Non-numeric / non-date strings and multi-cell ranges return `XlError.VALUE`.
    """
    serial = to_number(cast(CellValue, serial_number))
    if isinstance(serial, CoreXlError):
        return serial
    if not math.isfinite(serial) or serial < 0.0:
        return CoreXlError.NUM
    day_num = int(serial)
    if day_num > _EXCEL_MAX_SERIAL:
        return CoreXlError.NUM
    if day_num == 0:
        return (1900, 1, 0)
    if day_num < 60:
        resolved = _EXCEL_PRE_LOTUS_EPOCH_DATE + timedelta(days=day_num)
        return (resolved.year, resolved.month, resolved.day)
    if day_num == 60:
        return (1900, 2, 29)
    resolved = _EXCEL_EPOCH_DATE + timedelta(days=day_num)
    return (resolved.year, resolved.month, resolved.day)

def _extract_date_part(args: tuple[object, ...], index: int) -> int | CoreXlError:
    """Validate single-argument arity and return the requested `(year, month, day)` component."""
    for arg in args:
        if isinstance(arg, CoreXlError):
            return arg
    if len(args) != 1:
        return CoreXlError.VALUE
    ymd = _serial_to_ymd(args[0])
    if isinstance(ymd, CoreXlError):
        return ymd
    return ymd[index]

def _sum_and_count(*args: CellValue) -> tuple[float, int] | CoreXlError:
    """Accumulate numeric values for `SUM`/`AVERAGE` with KB 78113 zero snapping.

    Saves `prev = total` before every numeric addend (whether from a range,
    cell reference, or coerced direct scalar) and snaps the final total against
    `prev` via `snap_close_to_zero`. A trailing zero addend of any kind (`0`,
    `FALSE`, `"0"`, an omitted argument, or a `0` cell) leaves `prev` equal to
    the residue so the residue survives, matching live Excel.
    """
    total = 0.0
    prev = 0.0
    count = 0
    for value in _iter_aggregate_numbers(*args):
        if isinstance(value, CoreXlError):
            return value
        prev = total
        total += value
        count += 1
    return (snap_close_to_zero(total, prev), count)

def abs_number(*args: CellValue) -> float | CoreXlError:
    """Return the absolute value of a number (Excel ``ABS``)."""
    if len(args) != 1:
        return CoreXlError.VALUE
    n = to_number(args[0])
    if isinstance(n, CoreXlError):
        return n
    return float(abs(n))

def average_cells(*args: CellValue) -> float | CoreXlError:
    """Return the arithmetic mean of numeric cells with KB 78113 zero snapping.

    Uses the same last-addition accumulation and close-to-zero snapping as
    `sum_cells` before dividing by the numeric count. Returns `#DIV/0!` when no
    numeric values are present.
    """
    acc = _sum_and_count(*args)
    if isinstance(acc, CoreXlError):
        return acc
    total, count = acc
    if count == 0:
        return CoreXlError.DIV
    return float(total / count)

def count_cells(*args: CellValue) -> int:
    """Count numbers (Excel `COUNT`).

    Range/array arguments count only numeric cells. Direct arguments also count
    booleans and numeric text (`COUNT(1, "2", TRUE)` is 3). Errors and omitted
    arguments are never counted, and never propagate.
    """
    count = 0
    for arg in args:
        grid = Grid.wrap(arg)
        if grid is not None:
            count += sum((1 for cell in grid.iter_raw() if isinstance(cell, numbers.Real) and (not isinstance(cell, bool))))
        elif arg is not None and (not isinstance(arg, CoreXlError)):
            count += not isinstance(to_number(arg), CoreXlError)
    return count

def day_of_date(*args: object) -> int | CoreXlError:
    """Return the day of the month (0..31) of an Excel date (Excel `DAY`)."""
    return _extract_date_part(args, 2)

def excel_compare_key(value: FormulaValue) -> tuple[int, float | str | bool]:
    """Return `(type_rank, key)` using Excel's number < text < logical order.

    A blank (`None`) compares as the number `0`. `date`/`datetime`/`time` values
    compare as their Excel serial numbers. The empty string is text. Comparison
    never coerces across types.
    """
    if value is None:
        return (0, 0.0)
    if isinstance(value, bool):
        return (2, value)
    if isinstance(value, numbers.Real):
        return (0, float(value))
    if isinstance(value, (date, time)):
        serial = to_number(cast(CellValue, value))
        if not isinstance(serial, CoreXlError):
            return (0, serial)
    if isinstance(value, str):
        return (1, excel_casefold(value))
    return (1, excel_casefold(to_string(value)))

def _compare_values(cell: object, lookup: object) -> int | None:
    """Compare a lookup cell against `lookup` when both share an Excel type.

    Returns `-1`, `0`, or `1` when `cell` and `lookup` belong to the same
    Excel value type (number, text, or logical), or `None` when `cell` is
    blank, either side is an error, or their types differ. A blank `lookup`
    value compares as numeric `0` (matching `_exact_match`).
    """
    cell = _as_scalar(cell)
    lookup = _as_scalar(lookup)
    if cell is None or isinstance(cell, CoreXlError) or isinstance(lookup, CoreXlError):
        return None
    cell_key = excel_compare_key(cast(CellValue, cell))
    lookup_key = excel_compare_key(cast(CellValue, lookup))
    if cell_key[0] != lookup_key[0]:
        return None
    if cell_key == lookup_key:
        return 0
    return -1 if _key_before(cell_key, lookup_key) else 1

def _approximate_match_index(cells: Iterable[Scalar], lookup_value: object, *, descending: bool=False) -> int | None:
    """Return the 0-based index of the last matching cell in a sorted scan.

    Blank, error, and mismatched-type cells in the lookup vector are skipped,
    matching Excel's approximate `LOOKUP`, `MATCH` (`match_type` `1` / `-1`),
    `VLOOKUP`, and `HLOOKUP`.
    """
    last_match: int | None = None
    for i, cell in enumerate(cells):
        cmp = _compare_values(cell, lookup_value)
        if cmp is None:
            continue
        if cmp >= 0 if descending else cmp <= 0:
            last_match = i
        else:
            break
    return last_match

def compare_scalars(op: str, left: FormulaValue, right: FormulaValue) -> bool | CoreXlError:
    """Compare two scalar cell values using Excel type-rank and blank coercion rules.

    Non-blank operands follow Excel's `number < text < logical` order without
    cross-type coercion. Numeric comparisons normalize to Excel's 15 significant
    digits so binary rounding residue beyond the 15th significant digit compares
    equal. A blank (`None`) operand coerces to match the other operand's type
    (`0.0` against numbers, `""` against text, `False` against booleans); two
    blanks compare equal.
    """
    if isinstance(left, CoreXlError):
        return left
    if isinstance(right, CoreXlError):
        return right
    if left is None and right is None:
        return _apply_cmp(op, 0)
    if left is None:
        right_rank, right_key = excel_compare_key(right)
        left_rank, left_key = (right_rank, _BLANK_KEY_FOR_RANK[right_rank])
    elif right is None:
        left_rank, left_key = excel_compare_key(left)
        right_rank, right_key = (left_rank, _BLANK_KEY_FOR_RANK[left_rank])
    else:
        left_rank, left_key = excel_compare_key(left)
        right_rank, right_key = excel_compare_key(right)
    if left_rank != right_rank:
        cmp = -1 if left_rank < right_rank else 1
    elif left_rank == 0:
        cmp = compare_numbers(float(left_key), float(right_key))
    elif left_key == right_key:
        cmp = 0
    elif left_rank == 1:
        cmp = -1 if str(left_key) < str(right_key) else 1
    else:
        cmp = -1 if bool(left_key) < bool(right_key) else 1
    return _apply_cmp(op, cmp)

def _compare_scalars(op: str, left: FormulaValue, right: FormulaValue) -> bool | CoreXlError:
    return compare_scalars(op, left, right)

def exp_number(*args: CellValue) -> float | CoreXlError:
    """Return e raised to the power of a number (Excel ``EXP``)."""
    if len(args) != 1:
        return CoreXlError.VALUE
    n = to_number(args[0])
    if isinstance(n, CoreXlError):
        return n
    try:
        return float(math.exp(n))
    except OverflowError:
        return CoreXlError.NUM

def index_cells(array: object, row_num: object=None, col_num: object=None) -> object:
    """Excel INDEX over a lazy grid or nested-list array.

    Returns a scalar cell value, or a row/column slice (`Range` or nested list)
    when only one of `row_num` / `col_num` selects a multi-cell vector.

    A `row_num` or `col_num` of `0` selects the entire column or row (Excel
    whole-vector form). Both `0` returns the full array (or the single cell
    when 1x1). `col_num is None` is the two-argument form: a vector index, or
    `#REF!` when `array` has more than one row and column. Callers pass `0` for
    an empty third argument (`INDEX(array, row,)`).
    """
    if isinstance(array, CoreXlError):
        return array
    grid = Grid.wrap(array)
    if grid is None:
        return CoreXlError.VALUE
    nrows, ncols = (grid.nrows, grid.ncols)
    row_omitted = row_num is None
    col_omitted = col_num is None
    if row_omitted and col_omitted:
        if nrows == 1 and ncols == 1:
            return grid.at(0, 0)
        if nrows == 1:
            return grid.at(0, ncols - 1)
        if ncols == 1:
            return grid.at(nrows - 1, 0)
        return CoreXlError.VALUE
    if row_omitted:
        col_s = as_scalar(col_num)
        if isinstance(col_s, CoreXlError):
            return col_s
        cn = to_number(cast(CellValue, col_s))
        if isinstance(cn, CoreXlError):
            return cn
        col = int(cn)
        if col == 0:
            return _whole_grid_value(grid)
        if col < 1 or col > ncols:
            return CoreXlError.REF
        if nrows == 1:
            return grid.at(0, col - 1)
        return grid.col_slice(col - 1)
    row_s = as_scalar(row_num)
    if isinstance(row_s, CoreXlError):
        return row_s
    rn = to_number(cast(CellValue, row_s))
    if isinstance(rn, CoreXlError):
        return rn
    row = int(rn)
    if col_omitted:
        if row == 0:
            return _whole_grid_value(grid)
        if nrows == 1:
            if row < 1 or row > ncols:
                return CoreXlError.REF
            return grid.at(0, row - 1)
        if ncols == 1:
            if row < 1 or row > nrows:
                return CoreXlError.REF
            return grid.at(row - 1, 0)
        return CoreXlError.REF
    col_s = as_scalar(col_num)
    if isinstance(col_s, CoreXlError):
        return col_s
    cn = to_number(cast(CellValue, col_s))
    if isinstance(cn, CoreXlError):
        return cn
    col = int(cn)
    if row == 0 and col == 0:
        return _whole_grid_value(grid)
    if row == 0:
        if col < 1 or col > ncols:
            return CoreXlError.REF
        if nrows == 1:
            return grid.at(0, col - 1)
        return grid.col_slice(col - 1)
    if col == 0:
        if row < 1 or row > nrows:
            return CoreXlError.REF
        if ncols == 1:
            return grid.at(row - 1, 0)
        return grid.row_slice(row - 1)
    if nrows == 1:
        if row < 1 or row > ncols:
            return CoreXlError.REF
        return grid.at(0, row - 1)
    if ncols == 1:
        if row < 1 or row > nrows:
            return CoreXlError.REF
        return grid.at(row - 1, 0)
    if row < 1 or row > nrows:
        return CoreXlError.REF
    if col < 1 or col > ncols:
        return CoreXlError.REF
    return grid.at(row - 1, col - 1)

def large_kth(array: CellValue, k: CellValue) -> float | CoreXlError:
    """Return the k-th largest numeric value."""
    kk = to_number(k)
    if isinstance(kk, CoreXlError):
        return kk
    kth = int(kk)
    if kth < 1:
        return CoreXlError.NUM
    nums: list[float] = []
    for v in flatten(array):
        if isinstance(v, CoreXlError):
            return v
        if v is None or isinstance(v, bool):
            continue
        if isinstance(v, numbers.Real) and (not isinstance(v, bool)):
            nums.append(float(v))
    if kth > len(nums):
        return CoreXlError.NUM
    nums.sort(reverse=True)
    return float(nums[kth - 1])

def left_chars(text: CellValue, num_chars: CellValue=1) -> str | CoreXlError:
    """Return the leftmost characters of text."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    s = to_string(cast(CellValue, scalar))
    n = to_number(num_chars)
    if isinstance(n, CoreXlError):
        return n
    chars = int(n)
    if chars < 0:
        return CoreXlError.VALUE
    return s[:chars]

def lookup_cells(lookup_value: object, lookup_vector_or_array: object, result_vector: object=None) -> Scalar:
    """Excel LOOKUP over a lazy grid or nested-list array.

    Error values and mismatched-type cells in the lookup vector are skipped
    (Excel), so idioms such as `LOOKUP(2, 1/(rng<>0), rng)` return the last
    matching numeric entry.
    """
    if isinstance(lookup_value, CoreXlError):
        return lookup_value
    grid = _coerce_grid(lookup_vector_or_array)
    if grid is None:
        return CoreXlError.VALUE
    if isinstance(grid, CoreXlError):
        return grid
    result_grid = _coerce_grid(result_vector) if result_vector is not None else None
    if result_vector is not None and result_grid is None:
        return CoreXlError.VALUE
    if isinstance(result_grid, CoreXlError):
        return result_grid
    if result_grid is None:
        vector = _vector_of(grid)
        if vector is not None:
            lookup_flat = vector
            result_flat = vector
        elif grid.nrows >= grid.ncols:
            lookup_flat = Grid.wrap(grid.col_slice(0))
            result_flat = Grid.wrap(grid.col_slice(grid.ncols - 1))
            assert lookup_flat is not None and result_flat is not None
        else:
            lookup_flat = Grid.wrap(grid.row_slice(0))
            result_flat = Grid.wrap(grid.row_slice(grid.nrows - 1))
            assert lookup_flat is not None and result_flat is not None
    else:
        if _vector_of(grid) is None or _vector_of(result_grid) is None:
            return CoreXlError.NA
        if grid.size != result_grid.size:
            return CoreXlError.NA
        lookup_flat = grid
        result_flat = result_grid
    last_match_idx = _approximate_match_index((lookup_flat.at_flat(i) for i in range(lookup_flat.size)), lookup_value)
    if last_match_idx is None:
        return CoreXlError.NA
    return result_flat.at_flat(last_match_idx)

def map_arithmetic(op: str, left: object, right: object, *, snap_near_zero: bool=False) -> object:
    """Element-wise arithmetic over scalar or broadcast array operands.

    Array results embed per-element ``XlError`` values rather than collapsing
    the whole operation to a scalar error.
    """
    pair = _broadcast_grids(left, right)
    if isinstance(pair, CoreXlError):
        return pair
    if pair is None:
        return _apply_arithmetic_cell(op, cast(Scalar, left), cast(Scalar, right), snap_near_zero=snap_near_zero)
    arr_left, arr_right = pair
    result: list[list[CellValue]] = []
    for row0 in range(arr_left.nrows):
        out_row: list[CellValue] = []
        for col0 in range(arr_left.ncols):
            out_row.append(_apply_arithmetic_cell(op, arr_left.at(row0, col0), arr_right.at(row0, col0), snap_near_zero=snap_near_zero))
        result.append(out_row)
    return result

def map_compare(op: str, left: object, right: object) -> object:
    """Element-wise comparison over scalar or broadcast array operands."""
    pair = _broadcast_grids(left, right)
    if isinstance(pair, CoreXlError):
        return pair
    if pair is None:
        return compare_scalars(op, cast(CellValue, left), cast(CellValue, right))
    arr_left, arr_right = pair
    result: list[list[CellValue]] = []
    for row0 in range(arr_left.nrows):
        out_row: list[CellValue] = []
        for col0 in range(arr_left.ncols):
            cell = compare_scalars(op, cast(CellValue, arr_left.at(row0, col0)), cast(CellValue, arr_right.at(row0, col0)))
            if isinstance(cell, CoreXlError):
                return cell
            out_row.append(cell)
        result.append(out_row)
    return result

def map_unary(op: str, value: object) -> object:
    """Apply a unary Excel operator over scalar or array operands."""
    grid = Grid.wrap(value)
    if grid is None:
        if isinstance(value, CoreXlError):
            return value
        number = to_number(cast(CellValue, value))
        if isinstance(number, CoreXlError):
            return number
        if op == '-':
            return -number
        if op == '+':
            return +number
        if op == '%':
            return number / 100.0
        raise ValueError(f'Unknown unary operator: {op}')
    result: list[list[CellValue]] = []
    for row0 in range(grid.nrows):
        out_row: list[CellValue] = []
        for col0 in range(grid.ncols):
            cell = grid.at(row0, col0)
            if isinstance(cell, CoreXlError):
                return cell
            number = to_number(cast(CellValue, cell))
            if isinstance(number, CoreXlError):
                return number
            if op == '-':
                out_row.append(-number)
            elif op == '+':
                out_row.append(+number)
            elif op == '%':
                out_row.append(number / 100.0)
            else:
                raise ValueError(f'Unknown unary operator: {op}')
        result.append(out_row)
    return result

def max_cells(*args: CellValue) -> float | CoreXlError:
    """Return the maximum of numeric cells."""
    found = False
    current = 0.0
    for value in _iter_aggregate_numbers(*args):
        if isinstance(value, CoreXlError):
            return value
        if not found or value > current:
            current = value
            found = True
    if not found:
        return 0.0
    return current

def mid_chars(text: CellValue, start_num: CellValue, num_chars: CellValue) -> str | CoreXlError:
    """Return characters from the middle of text."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    s = to_string(cast(CellValue, scalar))
    start = to_number(start_num)
    if isinstance(start, CoreXlError):
        return start
    num = to_number(num_chars)
    if isinstance(num, CoreXlError):
        return num
    start_idx = int(start) - 1
    chars = int(num)
    if start_idx < 0 or chars < 0:
        return CoreXlError.VALUE
    return s[start_idx:start_idx + chars]

def min_cells(*args: CellValue) -> float | CoreXlError:
    """Return the minimum of numeric cells."""
    found = False
    current = 0.0
    for value in _iter_aggregate_numbers(*args):
        if isinstance(value, CoreXlError):
            return value
        if not found or value < current:
            current = value
            found = True
    if not found:
        return 0.0
    return current

def month_of_date(*args: object) -> int | CoreXlError:
    """Return the month (1..12) of an Excel date (Excel `MONTH`)."""
    return _extract_date_part(args, 1)

def normdist_value(x: CellValue, mean: CellValue, standard_dev: CellValue, cumulative: CellValue) -> float | CoreXlError:
    """Return the normal distribution value."""
    xx = to_number(x)
    if isinstance(xx, CoreXlError):
        return xx
    mm = to_number(mean)
    if isinstance(mm, CoreXlError):
        return mm
    sd = to_number(standard_dev)
    if isinstance(sd, CoreXlError):
        return sd
    if sd <= 0:
        return CoreXlError.NUM
    cc = to_bool(cumulative)
    if isinstance(cc, CoreXlError):
        return cc
    z = (xx - mm) / sd
    if cc:
        return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
    return 1.0 / (sd * math.sqrt(2.0 * math.pi)) * math.exp(-0.5 * z * z)

def npv_cells(rate: CellValue, *values: CellValue) -> float | CoreXlError:
    """Return net present value for a rate and cash flows (Excel `NPV`).

    Cash flows follow `SUM` argument semantics: text, booleans and blanks inside
    references are skipped (they do not occupy a period); direct arguments coerce.
    Ranges with no numeric cells evaluate to `0.0`; omitting cash-flow arguments
    entirely returns `#VALUE!`. After scanning cash-flow arguments for errors,
    a rate of `-1` returns `#DIV/0!` even when every cash-flow cell is skipped.
    """
    r = to_number(rate)
    if isinstance(r, CoreXlError):
        return r
    if not values:
        return CoreXlError.VALUE
    if r == -1:
        for n in _iter_aggregate_numbers(*values):
            if isinstance(n, CoreXlError):
                return n
        return CoreXlError.DIV
    result = 0.0
    for period, n in enumerate(_iter_aggregate_numbers(*values), start=1):
        if isinstance(n, CoreXlError):
            return n
        result += n / (1 + r) ** period
    return result

def numbervalue_parse(text: CellValue, decimal_separator: CellValue='.', group_separator: CellValue=None) -> float | CoreXlError:
    """Convert text to a number with explicit separators (Excel `NUMBERVALUE`).

    Only the first character of each separator is used. An omitted group
    separator defaults to `,` unless that is the decimal separator. Spaces are
    ignored anywhere, empty text is `0`, and each trailing `%` divides by 100.
    """
    if isinstance(text, CoreXlError):
        return text
    if isinstance(decimal_separator, CoreXlError):
        return decimal_separator
    if isinstance(group_separator, CoreXlError):
        return group_separator
    if not isinstance(text, str):
        return to_number(text)
    dec_sep = to_string(decimal_separator)[:1]
    if group_separator is None:
        grp_sep = '' if dec_sep == ',' else ','
    else:
        grp_sep = to_string(group_separator)[:1]
    if dec_sep == '' or dec_sep == grp_sep:
        return CoreXlError.VALUE
    s = ''.join(text.split())
    if s == '':
        return 0.0
    currency_symbols = '$€£¥'
    s = s.strip(currency_symbols)
    if s == '':
        return CoreXlError.VALUE
    negative = False
    if s.startswith('(') and s.endswith(')'):
        negative = True
        s = s[1:-1]
        if s == '':
            return CoreXlError.VALUE
    percent_count = len(s) - len(s.rstrip('%'))
    s = s.rstrip('%')
    if s == '':
        return CoreXlError.VALUE
    sign = 1.0
    if s.startswith(('+', '-')):
        if s[0] == '-':
            sign = -1.0
        s = s[1:]
    s = s.strip(currency_symbols)
    if s == '' or s.count(dec_sep) > 1:
        return CoreXlError.VALUE
    integer_part, _, fraction_part = s.partition(dec_sep)
    if grp_sep and grp_sep in fraction_part:
        return CoreXlError.VALUE
    if grp_sep:
        integer_part = integer_part.replace(grp_sep, '')
    try:
        value = float(f'{integer_part}.{fraction_part}' if fraction_part else integer_part)
    except ValueError:
        return CoreXlError.VALUE
    value /= 100.0 ** percent_count
    if negative:
        value = -abs(value)
    return value * sign

def rank_number(number: CellValue, ref: CellValue, order: CellValue=0) -> int | CoreXlError:
    """Return the rank of a number within a reference range."""
    nn = to_number(number)
    if isinstance(nn, CoreXlError):
        return nn
    oo = to_number(order)
    if isinstance(oo, CoreXlError):
        return oo
    ascending = int(oo) != 0
    nums: list[float] = []
    for v in flatten(ref):
        if isinstance(v, CoreXlError):
            return v
        if v is None or isinstance(v, bool):
            continue
        if isinstance(v, numbers.Real) and (not isinstance(v, bool)):
            nums.append(float(v))
    if nn not in nums:
        return CoreXlError.NA
    if ascending:
        return 1 + sum((1 for v in nums if v < nn))
    return 1 + sum((1 for v in nums if v > nn))

def reference_arithmetic_array(op: str, arr_left: Any, arr_right: Any, *, snap_near_zero: bool=False) -> Any | CoreXlError:
    """Element-wise arithmetic over broadcast object ndarrays.

    Per-element errors (operand sentinels, coercion failures, ``#DIV/0!``,
    ``#NUM!``) are embedded in the result array rather than collapsing the
    whole operation to a scalar error (Excel array arithmetic).
    """
    import numpy as np
    result = np.empty(arr_left.shape, dtype=object)
    for indices in np.ndindex(arr_left.shape):
        left_cell = arr_left[indices]
        right_cell = arr_right[indices]
        if isinstance(left_cell, CoreXlError):
            result[indices] = left_cell
            continue
        if isinstance(right_cell, CoreXlError):
            result[indices] = right_cell
            continue
        ln = to_number(left_cell)
        rn = to_number(right_cell)
        if isinstance(ln, CoreXlError):
            result[indices] = ln
            continue
        if isinstance(rn, CoreXlError):
            result[indices] = rn
            continue
        result[indices] = apply_arithmetic(op, ln, rn, snap_near_zero=snap_near_zero)
    return result

def reference_compare_array(op: str, arr_left: Any, arr_right: Any) -> Any | CoreXlError:
    """Element-wise comparison over broadcast object ndarrays (C-order, fail-fast)."""
    import numpy as np
    result = np.empty(arr_left.shape, dtype=object)
    for indices in np.ndindex(arr_left.shape):
        cell = compare_scalars(op, arr_left[indices], arr_right[indices])
        if isinstance(cell, CoreXlError):
            return cell
        result[indices] = cell
    return result

def right_chars(text: CellValue, num_chars: CellValue=1) -> str | CoreXlError:
    """Return the rightmost characters of text."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    s = to_string(cast(CellValue, scalar))
    n = to_number(num_chars)
    if isinstance(n, CoreXlError):
        return n
    chars = int(n)
    if chars < 0:
        return CoreXlError.VALUE
    if chars == 0:
        return ''
    return s[-chars:]

def round_number(number: CellValue, num_digits: CellValue) -> float | CoreXlError:
    """Round a number to the given number of digits (Excel `ROUND`).

    Normalizes to 15 significant digits first (matching Excel's rounding
    precision) and rounds halfway cases away from zero (`ROUND(2.5, 0)` is `3`)
    rather than Python's ties-to-even `round`.
    """
    n = to_number(number)
    if isinstance(n, CoreXlError):
        return n
    d = to_number(num_digits)
    if isinstance(d, CoreXlError):
        return d
    return _round_decimal(n, int(d), ROUND_HALF_UP)

def rounddown_number(number: CellValue, num_digits: CellValue) -> float | CoreXlError:
    """Round a number down toward zero to the given number of digits (Excel `ROUNDDOWN`).

    Normalizes to 15 significant digits before truncating toward zero so binary
    floating-point residue slightly below a decimal boundary (such as
    `1.005 * 100`) does not drop an extra unit.
    """
    n = to_number(number)
    if isinstance(n, CoreXlError):
        return n
    d = to_number(num_digits)
    if isinstance(d, CoreXlError):
        return d
    return _round_decimal(n, int(d), ROUND_DOWN)

def stdev_cells(*args: CellValue) -> float | CoreXlError:
    """Return sample standard deviation of numeric cells."""
    nums: list[float] = []
    for value in _iter_aggregate_numbers(*args):
        if isinstance(value, CoreXlError):
            return value
        nums.append(value)
    if len(nums) < 2:
        return CoreXlError.DIV
    mean = sum(nums) / len(nums)
    variance = sum(((x - mean) ** 2 for x in nums)) / (len(nums) - 1)
    return float(variance ** 0.5)

def substitute_text(text: CellValue, old_text: CellValue, new_text: CellValue, instance_num: object=_SUBSTITUTE_ALL) -> str | CoreXlError:
    """Replace occurrences of `old_text` with `new_text` (Excel `SUBSTITUTE`)."""
    text_scalar = as_scalar(text)
    if isinstance(text_scalar, CoreXlError):
        return text_scalar
    old_scalar = as_scalar(old_text)
    if isinstance(old_scalar, CoreXlError):
        return old_scalar
    new_scalar = as_scalar(new_text)
    if isinstance(new_scalar, CoreXlError):
        return new_scalar
    s = to_string(cast(CellValue, text_scalar))
    old_str = to_string(cast(CellValue, old_scalar))
    new_str = to_string(cast(CellValue, new_scalar))
    if instance_num is _SUBSTITUTE_ALL:
        if old_str == '':
            return s
        return s.replace(old_str, new_str)
    inst_num = to_number(cast(CellValue, instance_num))
    if isinstance(inst_num, CoreXlError):
        return inst_num
    occurrence = int(inst_num)
    if occurrence < 1:
        return CoreXlError.VALUE
    if old_str == '':
        return s
    start = 0
    for _ in range(occurrence):
        pos = s.find(old_str, start)
        if pos == -1:
            return s
        start = pos + len(old_str)
    pos = start - len(old_str)
    return s[:pos] + new_str + s[start:]

def sum_cells(*args: CellValue) -> float | CoreXlError:
    """Return the sum of numeric cells with Excel KB 78113 zero snapping.

    Range and cell-reference arguments ignore blanks, text, and booleans;
    direct scalar arguments coerce via `to_number`. If the last numeric
    addition cancels the running total within Excel's 50-bit KB 78113
    threshold, the residue snaps to exact `0.0`.
    """
    acc = _sum_and_count(*args)
    if isinstance(acc, CoreXlError):
        return acc
    return acc[0]

def sumproduct_operand(cell: CellValue) -> float | CoreXlError:
    """Coerce one SUMPRODUCT array element.

    Excel treats text and booleans in arrays as 0 (not `#VALUE!`); `--(cond)`
    is the idiom that turns booleans into numbers first. `XlError` is a
    `StrEnum`, so errors are checked before the `str` branch.
    """
    if isinstance(cell, CoreXlError):
        return cell
    if isinstance(cell, (str, bool)):
        return 0.0
    return to_number(cell)

def sumproduct_cells(*args: CellValue) -> float | CoreXlError:
    """Return the sum of element-wise products across aligned array arguments."""
    if len(args) == 0:
        return 0.0
    grids = [_as_grid(arg) for arg in args]
    shape = (grids[0].nrows, grids[0].ncols)
    for grid in grids[1:]:
        if (grid.nrows, grid.ncols) != shape:
            return CoreXlError.VALUE
    result = 0.0
    for index0 in range(grids[0].size):
        product = 1.0
        for grid in grids:
            number = sumproduct_operand(cast(CellValue, grid.at_flat(index0)))
            if isinstance(number, CoreXlError):
                return number
            product *= number
        result += product
    return result

def text_format(value: CellValue, format_text: CellValue) -> str | CoreXlError:
    """Format a value as text using an Excel format code (Excel `TEXT`).

    Booleans pass through as `"TRUE"`/`"FALSE"`. Numeric values and numeric
    strings are formatted with `format_excel_text`; non-numeric text uses a
    4th text section or single-section `@` format when present, and otherwise
    passes through unchanged.
    """
    scalar = as_scalar(value)
    if isinstance(scalar, CoreXlError):
        return scalar
    fmt_scalar = as_scalar(format_text)
    if isinstance(fmt_scalar, CoreXlError):
        return fmt_scalar
    fmt = to_string(cast(CellValue, fmt_scalar))
    if isinstance(scalar, bool):
        return format_excel_text(scalar, fmt)
    n = to_number(cast(CellValue, scalar))
    if isinstance(n, CoreXlError):
        return format_excel_text(to_string(cast(CellValue, scalar)), fmt)
    return format_excel_text(n, fmt)

def try_fastpath_arithmetic_array(op: str, arr_left: Any, arr_right: Any) -> Any | CoreXlError | None:
    return None

def try_fastpath_compare_array(op: str, arr_left: Any, arr_right: Any) -> Any | CoreXlError | None:
    return None

def try_fastpath_concat_array(arr_left: Any, arr_right: Any) -> Any | None:
    return None

def _apply_large_grid_binary(op: str | None, left: object, right: object, left_grid: Grid | None, right_grid: Grid | None, *, kind: str, snap_near_zero: bool=False) -> FormulaValue | None:
    """Materialize large grids once, then run fastpath or reference loops.

    Returns `None` when operands are below ``MIN_OPERATOR_FASTPATH_CELLS`` (or
    cannot form a grid pair) so the caller can use shared ``map_*`` loops.
    When this path materializes, a fastpath miss reuses the same arrays via
    ``reference_*_array`` — it does not fall through to a second Range walk.

    Without NumPy (`fast` extra), always returns `None` so callers use
    ``operator_maps``.
    """
    if np is None:
        return None
    if left_grid is None and right_grid is None:
        return None
    if left_grid is not None and right_grid is not None:
        if (left_grid.nrows, left_grid.ncols) != (right_grid.nrows, right_grid.ncols):
            return None
        if left_grid.size < MIN_OPERATOR_FASTPATH_CELLS:
            return None
        arr_left = _materialize_grid(left_grid)
        arr_right = _materialize_grid(right_grid)
    elif left_grid is not None:
        if left_grid.size < MIN_OPERATOR_FASTPATH_CELLS:
            return None
        arr_left = _materialize_grid(left_grid)
        arr_right = np.full(arr_left.shape, right, dtype=object)
    else:
        assert right_grid is not None
        if right_grid.size < MIN_OPERATOR_FASTPATH_CELLS:
            return None
        arr_right = _materialize_grid(right_grid)
        arr_left = np.full(arr_right.shape, left, dtype=object)
    if kind == 'compare':
        assert op is not None
        fast = try_fastpath_compare_array(op, arr_left, arr_right)
        if fast is not None:
            return _as_cell_result(fast)
        return _as_cell_result(reference_compare_array(op, arr_left, arr_right))
    if kind == 'concat':
        fast = try_fastpath_concat_array(arr_left, arr_right)
        if fast is not None:
            return _as_cell_result(fast)
        return _as_cell_result(reference_concat_array(arr_left, arr_right))
    assert op is not None
    if not snap_near_zero:
        fast = try_fastpath_arithmetic_array(op, arr_left, arr_right)
        if fast is not None:
            return _as_cell_result(fast)
    return _as_cell_result(reference_arithmetic_array(op, arr_left, arr_right, snap_near_zero=snap_near_zero))

def _xl_arithmetic(op: str, left: FormulaValue, right: FormulaValue, *, snap_near_zero: bool=False) -> FormulaValue:
    if isinstance(left, CoreXlError):
        return left
    if isinstance(right, CoreXlError):
        return right
    left_grid = Grid.wrap(left)
    right_grid = Grid.wrap(right)
    if left_grid is not None or right_grid is not None:
        large = _apply_large_grid_binary(op, left, right, left_grid, right_grid, kind='arithmetic', snap_near_zero=snap_near_zero)
        if large is not None:
            return large
        return cast(FormulaValue, map_arithmetic(op, left, right, snap_near_zero=snap_near_zero))
    ln = to_number(left)
    rn = to_number(right)
    if isinstance(ln, CoreXlError):
        return ln
    if isinstance(rn, CoreXlError):
        return rn
    return apply_arithmetic(op, ln, rn, snap_near_zero=snap_near_zero)

def _xl_compare(op: str, left: FormulaValue, right: FormulaValue) -> FormulaValue:
    if isinstance(left, CoreXlError):
        return left
    if isinstance(right, CoreXlError):
        return right
    left_grid = Grid.wrap(left)
    right_grid = Grid.wrap(right)
    if left_grid is not None or right_grid is not None:
        large = _apply_large_grid_binary(op, left, right, left_grid, right_grid, kind='compare')
        if large is not None:
            return large
        return cast(FormulaValue, map_compare(op, left, right))
    return _compare_scalars(op, left, right)

def _xl_concat(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    if isinstance(left, CoreXlError):
        return left
    if isinstance(right, CoreXlError):
        return right
    left_grid = Grid.wrap(left)
    right_grid = Grid.wrap(right)
    if left_grid is not None or right_grid is not None:
        large = _apply_large_grid_binary(None, left, right, left_grid, right_grid, kind='concat')
        if large is not None:
            return large
        return cast(FormulaValue, map_concat(left, right))
    return _concat_scalars(cast(CellValue, left), cast(CellValue, right))

def upper_text(text: CellValue) -> str | CoreXlError:
    """Return uppercase text."""
    scalar = as_scalar(text)
    if isinstance(scalar, CoreXlError):
        return scalar
    return to_string(cast(CellValue, scalar)).upper()

def value_from_text(text: CellValue) -> float | CoreXlError:
    """Convert locale-formatted text to a number (Excel VALUE).

    Unlike `NUMBERVALUE`, empty or all-space text is `#VALUE!`.
    """
    if isinstance(text, str) and text.strip() == '':
        return CoreXlError.VALUE
    parsed = numbervalue_parse(text)
    if parsed is CoreXlError.VALUE and isinstance(text, str):
        return to_number(text)
    return parsed

@lru_cache(maxsize=256)
def wildcard_regex(pattern: str, *, anchored: bool, trailing_tilde_literal: bool=True) -> re.Pattern[str]:
    """Compile an Excel wildcard pattern into a case-insensitive regex.

    `*` matches any run of characters (including line breaks), `?` any single
    character (including line breaks), and `~` escapes the next character.
    Criteria functions (`COUNTIF`, `SUMIF`, …) match the whole string
    (`anchored=True`) and treat a trailing `~` as literal; `SEARCH` finds the
    pattern anywhere (`anchored=False`) and ignores a trailing `~`.

    Args:
        pattern: Excel wildcard text.
        anchored: Whether the regex must match the whole string.
        trailing_tilde_literal: Whether a trailing unescaped `~` matches a
            literal tilde (`True` for criteria functions, `False` for `SEARCH`).

    Returns:
        The compiled pattern.
    """
    out: list[str] = ['\\A'] if anchored else []
    i = 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == '~':
            if i + 1 < len(pattern):
                i += 1
                out.append(re.escape(pattern[i]))
            elif trailing_tilde_literal:
                out.append(re.escape(ch))
        elif ch == '*':
            if not out or out[-1] != '.*':
                out.append('.*')
        elif ch == '?':
            out.append('.')
        else:
            out.append(re.escape(ch))
        i += 1
    if anchored:
        out.append('\\Z')
    return re.compile(''.join(out), re.IGNORECASE | re.DOTALL)

def _criteria_equals(cell_value: CellValue, target: float | bool | str) -> bool:
    """Equality criterion: numbers also match numeric text; text honours wildcards."""
    if isinstance(target, str):
        if not isinstance(cell_value, str):
            return False
        if any((ch in target for ch in '*?~')):
            return wildcard_regex(target, anchored=True).match(cell_value) is not None
        return excel_casefold(cell_value) == excel_casefold(target)
    if isinstance(target, bool):
        return isinstance(cell_value, bool) and cell_value == target
    if isinstance(cell_value, bool) or cell_value is None:
        return False
    if isinstance(cell_value, numbers.Real):
        return compare_numbers(float(cell_value), target) == 0
    if isinstance(cell_value, str):
        parsed = try_coerce_string_to_float(cell_value)
        return parsed is not None and compare_numbers(parsed, target) == 0
    return False

def _exact_match(lookup: object, cell: object, *, wildcards: bool) -> bool:
    """Excel exact-match equality for lookups.

    Values match only within one type (`1` never matches `"1"` or `TRUE`); text
    compares case-insensitively and, when `wildcards` is set, honours `*`, `?`
    and `~`. Blank and error cells never match; a blank lookup value is `0`.
    """
    lookup = _as_scalar(lookup)
    cell = _as_scalar(cell)
    if cell is None or isinstance(cell, CoreXlError) or isinstance(lookup, CoreXlError):
        return False
    if isinstance(lookup, str) and wildcards and any((ch in lookup for ch in '*?~')):
        return isinstance(cell, str) and wildcard_regex(lookup, anchored=True).match(cell) is not None
    return excel_compare_key(lookup) == excel_compare_key(cell)

def _value_matches_criteria(cell_value: CellValue, criteria: CellValue) -> bool:
    """Excel COUNTIF/AVERAGEIF/SUMIF/SUMIFS criteria matching.

    Equality coerces numeric text (`10` matches `"10"`); ordering never crosses
    types; `"<>x"` is the complement of `"=x"` (so it matches blanks and text);
    `"="` matches only blank cells while `""` also matches empty text. Error
    cells match only an explicit matching error criterion (or `"<>..."`).
    """
    if isinstance(criteria, CoreXlError):
        return cell_value is criteria
    if not isinstance(criteria, str):
        if isinstance(cell_value, CoreXlError):
            return False
        if criteria is None:
            return cell_value is None
        if isinstance(criteria, bool):
            return _criteria_equals(cell_value, criteria)
        if isinstance(criteria, numbers.Real):
            return _criteria_equals(cell_value, float(criteria))
        return _criteria_equals(cell_value, to_string(criteria))
    op, rhs = _parse_countif_criteria(criteria)
    if isinstance(cell_value, CoreXlError):
        rhs_err = CoreXlError.from_text(rhs)
        if op in (None, '='):
            return rhs_err is cell_value
        if op == '<>':
            return rhs_err is not cell_value
        return False
    if op is None or op == '=':
        if rhs == '':
            return cell_value is None or (op is None and cell_value == '')
        return _criteria_equals(cell_value, _criteria_operand(rhs))
    if op == '<>':
        if rhs == '':
            return cell_value is not None
        return not _criteria_equals(cell_value, _criteria_operand(rhs))
    return _criteria_orders(cell_value, op, _criteria_operand(rhs))

def _positions_matching_all(size: int, pairs: list[tuple[Grid, CellValue]]) -> Iterator[int]:
    """Yield flat positions where every `(grid, criteria)` pair matches.

    Stops checking a position at the first pair that fails, so later criteria
    ranges are not read for rejected positions.
    """
    for index0 in range(size):
        if all((_value_matches_criteria(cast(CellValue, grid.at_flat(index0)), criterion) for grid, criterion in pairs)):
            yield index0

def averageif_cells(range_values: CellValue, criteria: CellValue, average_range: CellValue | None=None) -> float | CoreXlError:
    """Return the average of `average_range` cells whose `range_values` cell matches `criteria`.

    Follows Excel AVERAGEIF: `average_range` defaults to `range_values`; only
    numbers are included in the average (text, booleans, and blanks in matched
    cells are skipped, not coerced); errors in rows that do not match are
    ignored, while an error in a matched average cell propagates. Returns
    `#DIV/0!` when no matched cell is numeric. An `XlError` criteria propagates.

    Args:
        range_values: Cells tested against `criteria`.
        criteria: Value or criteria string, as for `COUNTIF`.
        average_range: Cells to average. Must have the same shape as `range_values`.

    Returns:
        The arithmetic mean of matched numeric cells, `#DIV/0!` if none, or
        the first error found in a matched average cell.

    Raises:
        NotImplementedError: If `average_range` has a different shape from
            `range_values`. Excel resizes it from its top-left cell, which
            changes the formula's precedents; that is not supported.
    """
    if isinstance(criteria, CoreXlError):
        return criteria
    crit_grid = _as_grid(range_values)
    avg_grid = crit_grid if average_range is None else _as_grid(average_range)
    crit_shape = (crit_grid.nrows, crit_grid.ncols)
    avg_shape = (avg_grid.nrows, avg_grid.ncols)
    if crit_shape != avg_shape:
        raise NotImplementedError(f"AVERAGEIF average_range shape {avg_shape} differs from range shape {crit_shape}; Excel's average_range resizing is not supported")
    total = 0.0
    count = 0
    for index0 in range(crit_grid.size):
        crit_val = cast(CellValue, crit_grid.at_flat(index0))
        if not _value_matches_criteria(crit_val, criteria):
            continue
        value = crit_val if average_range is None else cast(CellValue, avg_grid.at_flat(index0))
        if isinstance(value, CoreXlError):
            return value
        if isinstance(value, numbers.Real) and (not isinstance(value, bool)):
            total += float(value)
            count += 1
    if count == 0:
        return CoreXlError.DIV
    return total / count

def countif_cells(range_values: CellValue, criteria: CellValue) -> int | CoreXlError:
    """Count cells matching criteria.

    Error cells in the range are skipped (Excel COUNTIF semantics), not
    propagated. Criteria that are themselves an `XlError` propagate.
    """
    if isinstance(criteria, CoreXlError):
        return criteria
    return sum((1 for v in _iter_arg_cells(range_values) if _value_matches_criteria(v, criteria)))

def hlookup_cells(lookup_value: object, table_array: object, row_index_num: object, range_lookup: object=True) -> Scalar:
    """Excel HLOOKUP over a lazy grid or nested-list array."""
    if isinstance(lookup_value, CoreXlError):
        return lookup_value
    rn = to_number(cast(CellValue, row_index_num))
    if isinstance(rn, CoreXlError):
        return rn
    row_index = int(rn)
    if row_index < 1:
        return CoreXlError.VALUE
    grid = Grid.wrap(table_array)
    if grid is None:
        return CoreXlError.VALUE
    if row_index > grid.nrows:
        return CoreXlError.REF
    exact_match = not bool(range_lookup)
    if exact_match:
        for i in range(grid.ncols):
            if _exact_match(lookup_value, grid.at(0, i), wildcards=True):
                return grid.at(row_index - 1, i)
        return CoreXlError.NA
    last_match_idx = _approximate_match_index((grid.at(0, i) for i in range(grid.ncols)), lookup_value)
    if last_match_idx is None:
        return CoreXlError.NA
    return grid.at(row_index - 1, last_match_idx)

def match_cells(lookup_value: object, lookup_array: object, match_type: object=1) -> int | CoreXlError:
    """Excel MATCH over a lazy grid or nested-list array."""
    if isinstance(lookup_value, CoreXlError):
        return lookup_value
    if isinstance(lookup_array, CoreXlError):
        return lookup_array
    mt = to_number(cast(CellValue, match_type))
    if isinstance(mt, CoreXlError):
        return mt
    match_type_int = int(mt)
    grid = Grid.wrap(lookup_array)
    if grid is None:
        grid_wrapped = Grid.wrap([[lookup_array]])
        assert grid_wrapped is not None
        grid = grid_wrapped
    if grid.nrows > 1 and grid.ncols > 1:
        return CoreXlError.NA
    if match_type_int == 0:
        for i in range(grid.size):
            if _exact_match(lookup_value, grid.at_flat(i), wildcards=True):
                return i + 1
        return CoreXlError.NA
    last_match_idx = _approximate_match_index((grid.at_flat(i) for i in range(grid.size)), lookup_value, descending=match_type_int < 0)
    return CoreXlError.NA if last_match_idx is None else last_match_idx + 1

def search_text(find_text: CellValue, within_text: CellValue, start_num: CellValue=1) -> int | CoreXlError:
    """Return the 1-based position of `find_text` in `within_text` (Excel `SEARCH`).

    Matching is case-insensitive and supports Excel wildcards (`?`, `*`, `~`).
    Numbers and booleans are searched as their text. An empty `find_text`
    matches at `start_num`.

    Args:
        find_text: Text or wildcard pattern to find.
        within_text: Text to search.
        start_num: 1-based position to start from; truncated to an integer.

    Returns:
        The position of the first match at or after `start_num`; the first
        error argument; or `#VALUE!` when `start_num` is below 1 or past the
        end of `within_text`, or there is no match.
    """
    find_scalar = as_scalar(find_text)
    if isinstance(find_scalar, CoreXlError):
        return find_scalar
    within_scalar = as_scalar(within_text)
    if isinstance(within_scalar, CoreXlError):
        return within_scalar
    start_value = to_number(start_num)
    if isinstance(start_value, CoreXlError):
        return start_value
    within = to_string(cast(CellValue, within_scalar))
    if not math.isfinite(start_value):
        return CoreXlError.VALUE
    start = int(start_value)
    if start < 1 or start > len(within):
        return CoreXlError.VALUE
    find = to_string(cast(CellValue, find_scalar))
    if not find:
        return start
    found = wildcard_regex(find, anchored=False, trailing_tilde_literal=False).search(within, start - 1)
    return CoreXlError.VALUE if found is None else found.start() + 1

def sumif_cells(range_values: CellValue, criteria: CellValue, sum_range: CellValue | None=None) -> float | CoreXlError:
    """Return the sum of `sum_range` cells whose `range_values` cell matches `criteria`.

    Follows Excel SUMIF: `sum_range` defaults to `range_values`; only numbers are
    added (text, booleans and blanks in matched cells are skipped, not
    coerced); errors in rows that do not match are ignored, while an error in a
    matched sum cell propagates. An `XlError` criteria propagates.

    Args:
        range_values: Cells tested against `criteria`.
        criteria: Value or criteria string, as for `COUNTIF`.
        sum_range: Cells to add. Must have the same shape as `range_values`.

    Returns:
        The sum, or the first error found in a matched sum cell.

    Raises:
        NotImplementedError: If `sum_range` has a different shape from
            `range_values`. Excel resizes it from its top-left cell, which
            changes the formula's precedents; that is not supported.
    """
    if isinstance(criteria, CoreXlError):
        return criteria
    crit_grid = _as_grid(range_values)
    sum_grid = crit_grid if sum_range is None else _as_grid(sum_range)
    crit_shape = (crit_grid.nrows, crit_grid.ncols)
    sum_shape = (sum_grid.nrows, sum_grid.ncols)
    if crit_shape != sum_shape:
        raise NotImplementedError(f"SUMIF sum_range shape {sum_shape} differs from range shape {crit_shape}; Excel's sum_range resizing is not supported")
    total = 0.0
    for index0 in range(crit_grid.size):
        crit_val = cast(CellValue, crit_grid.at_flat(index0))
        if not _value_matches_criteria(crit_val, criteria):
            continue
        value = crit_val if sum_range is None else cast(CellValue, sum_grid.at_flat(index0))
        added = _add_matched_sum_cell(total, value)
        if isinstance(added, CoreXlError):
            return added
        total = added
    return total

def sumifs_cells(sum_range: CellValue, *criteria_pairs: CellValue) -> float | CoreXlError:
    """Return the sum of `sum_range` cells whose position matches every criteria pair.

    Follows Excel SUMIFS: a cell is added only when each `criteria_range` cell
    at the same position matches its criteria. Only numbers are added (text,
    booleans and blanks are skipped); errors in unmatched positions are
    ignored, while an error in a matched sum cell propagates. An error-valued
    criterion matches cells holding that same error rather than propagating.
    Unlike SUMIF, ranges whose shape differs from `sum_range` give `#VALUE!`:
    Excel does not resize them.

    Cells are read lazily: criteria ranges stop at the first pair that fails
    for a position, and the sum cell is read only for matching positions.

    Args:
        sum_range: Cells to add.
        *criteria_pairs: Alternating `criteria_range, criteria` arguments, at
            least one pair.

    Returns:
        The sum, the first error found in a matched sum cell, or `#VALUE!` for
        bad arity or mismatched shapes.
    """
    if not criteria_pairs or len(criteria_pairs) % 2:
        return CoreXlError.VALUE
    criteria = criteria_pairs[1::2]
    sum_grid = _as_grid(sum_range)
    shape = (sum_grid.nrows, sum_grid.ncols)
    crit_grids = [_as_grid(rng) for rng in criteria_pairs[0::2]]
    if any(((grid.nrows, grid.ncols) != shape for grid in crit_grids)):
        return CoreXlError.VALUE
    pairs = list(zip(crit_grids, criteria, strict=True))
    total = 0.0
    for index0 in _positions_matching_all(sum_grid.size, pairs):
        added = _add_matched_sum_cell(total, cast(CellValue, sum_grid.at_flat(index0)))
        if isinstance(added, CoreXlError):
            return added
        total = added
    return total

def vlookup_cells(lookup_value: object, table_array: object, col_index_num: object, range_lookup: object=True) -> Scalar:
    """Excel VLOOKUP over a lazy grid or nested-list array."""
    if isinstance(lookup_value, CoreXlError):
        return lookup_value
    cn = to_number(cast(CellValue, col_index_num))
    if isinstance(cn, CoreXlError):
        return cn
    col_index = int(cn)
    if col_index < 1:
        return CoreXlError.VALUE
    grid = Grid.wrap(table_array)
    if grid is None:
        return CoreXlError.VALUE
    if col_index > grid.ncols:
        return CoreXlError.REF
    exact_match = not bool(range_lookup)
    if exact_match:
        for i in range(grid.nrows):
            if _exact_match(lookup_value, grid.at(i, 0), wildcards=True):
                return grid.at(i, col_index - 1)
        return CoreXlError.NA
    last_match_idx = _approximate_match_index((grid.at(i, 0) for i in range(grid.nrows)), lookup_value)
    if last_match_idx is None:
        return CoreXlError.NA
    return grid.at(last_match_idx, col_index - 1)

def _core_add(left: FormulaValue, right: FormulaValue, *, snap_near_zero: bool=False) -> FormulaValue:
    return _xl_arithmetic('+', left, right, snap_near_zero=snap_near_zero)

def _shared_averageif(range_values: CellValue, criteria: CellValue, average_range: CellValue | None=None) -> float:
    """Return the average of cells matching criteria, raising on Excel errors."""
    return raise_if_sentinel_float(averageif_cells(range_values, criteria, average_range))

def _core_concat(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_concat(left, right)

def _shared_concatenate(*args: CellValue) -> str:
    """Concatenate text values, raising on Excel errors."""
    return raise_if_sentinel_str(concatenate_cells(*args))

def _shared_count(*args: CellValue) -> int:
    """Count numbers via the shared Excel `COUNT` implementation (never raises)."""
    return count_cells(*args)

def _shared_countif(range_values: CellValue, criteria: CellValue) -> int:
    """Count cells matching criteria, raising on Excel errors."""
    return raise_if_sentinel_int(countif_cells(range_values, criteria))

def _shared_day(*args: object) -> int:
    """Return the day of the month of an Excel date serial or `date`/`datetime`, raising on Excel errors."""
    return raise_if_sentinel_int(day_of_date(*args))

def _core_div(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_arithmetic('/', left, right)

def _core_eq(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('=', left, right)

def _core_ge(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('>=', left, right)

def _core_gt(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('>', left, right)

def _shared_hlookup(lookup_value: CellValue, table_array: CellValue, row_index_num: CellValue, range_lookup: CellValue=True) -> CellValue:
    return _raise_if_error(hlookup_cells(lookup_value, table_array, row_index_num, range_lookup))

def _shared_iferror(value_fn: Callable[[], CellValue], fallback_fn: Callable[[], CellValue]) -> CellValue:
    """Excel IFERROR over lazily-evaluated value and fallback thunks."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException as exc:
        value = exc.code
    if isinstance(value, CoreXlError):
        return _raise_if_error(_resolve_scalar(fallback_fn))
    return value

def _shared_ifna(value_fn: Callable[[], CellValue], fallback_fn: Callable[[], CellValue]) -> CellValue:
    """Excel IFNA: catch `#N/A` only; other Excel errors propagate."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException as exc:
        if exc.code != CoreXlError.NA:
            raise
        value = exc.code
    if _is_na_error(value):
        value = _resolve_scalar(fallback_fn)
    return _raise_if_error(value)

def _shared_isblank(value_fn: Callable[[], CellValue]) -> bool:
    """Excel ISBLANK: IS functions do not propagate errors."""
    try:
        value = value_fn()
    except XlErrorException:
        return False
    if isinstance(value, Range):
        if value.shape != (1, 1):
            return False
        value = value.value_at(1, 1)
    return value is None

def _shared_iserror(value_fn: Callable[[], CellValue]) -> bool:
    """Excel ISERROR: True when evaluating the argument produces any Excel error."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException:
        return True
    return isinstance(value, CoreXlError)

def _shared_isna(value_fn: Callable[[], CellValue]) -> bool:
    """Excel ISNA: True when evaluating the argument produces `#N/A`."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException as exc:
        return exc.code == CoreXlError.NA
    return _is_na_error(value)

def _shared_isnumber(value_fn: Callable[[], CellValue]) -> bool:
    """Excel ISNUMBER: False for errors; True only for non-bool numbers."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException:
        return False
    if isinstance(value, CoreXlError):
        return False
    return not isinstance(value, bool) and isinstance(value, (int, float))

def _shared_istext(value_fn: Callable[[], CellValue]) -> bool:
    """Excel ISTEXT: False for errors; True only for non-error strings."""
    try:
        value = _resolve_scalar(value_fn)
    except XlErrorException:
        return False
    return isinstance(value, str) and (not isinstance(value, CoreXlError))

def _shared_large(array: CellValue, k: CellValue) -> float:
    """Return the k-th largest value, raising on Excel errors."""
    return raise_if_sentinel_float(large_kth(array, k))

def _core_le(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('<=', left, right)

def _shared_left(text: CellValue, num_chars: CellValue=1) -> str:
    """Return the leftmost characters of text, raising on Excel errors."""
    return raise_if_sentinel_str(left_chars(text, num_chars))

def _shared_len(text: CellValue) -> int:
    """Return the character length of text, raising on Excel errors."""
    return raise_if_sentinel_int(len_text(text))

def _shared_lookup(lookup_value: CellValue, lookup_vector_or_array: CellValue, result_vector: CellValue=None) -> CellValue:
    return _raise_if_error(lookup_cells(lookup_value, lookup_vector_or_array, result_vector))

def _shared_lower(text: CellValue) -> str:
    """Return lowercase text, raising on Excel errors."""
    return raise_if_sentinel_str(lower_text(text))

def _core_lt(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('<', left, right)

def _shared_mid(text: CellValue, start_num: CellValue, num_chars: CellValue) -> str:
    """Return characters from the middle of text, raising on Excel errors."""
    return raise_if_sentinel_str(mid_chars(text, start_num, num_chars))

def _shared_month(*args: object) -> int:
    """Return the month of an Excel date serial or `date`/`datetime`, raising on Excel errors."""
    return raise_if_sentinel_int(month_of_date(*args))

def _core_mul(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_arithmetic('*', left, right)

def _core_ne(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_compare('<>', left, right)

def _core_neg(value: FormulaValue) -> FormulaValue:
    return cast(FormulaValue, map_unary('-', value))

def _shared_npv(rate: CellValue, *values: CellValue) -> float:
    """Return net present value, raising on Excel errors."""
    return raise_if_sentinel_float(npv_cells(rate, *values))

def _shared_numbervalue(text: CellValue, decimal_separator: CellValue='.', group_separator: CellValue=None) -> float:
    """Convert text to a number, raising on Excel errors."""
    return raise_if_sentinel_float(numbervalue_parse(text, decimal_separator, group_separator))

def _core_pos(value: FormulaValue) -> FormulaValue:
    return cast(FormulaValue, map_unary('+', value))

def _core_pow(left: FormulaValue, right: FormulaValue) -> FormulaValue:
    return _xl_arithmetic('^', left, right)

def _shared_rank(number: CellValue, ref: CellValue, order: CellValue=0) -> int:
    """Return the rank of a number in a list, raising on Excel errors."""
    return raise_if_sentinel_int(rank_number(number, ref, order))

def _shared_right(text: CellValue, num_chars: CellValue=1) -> str:
    """Return the rightmost characters of text, raising on Excel errors."""
    return raise_if_sentinel_str(right_chars(text, num_chars))

def _shared_round(number: CellValue, num_digits: CellValue) -> float:
    """Round a number, raising on Excel coercion errors."""
    return raise_if_sentinel_float(round_number(number, num_digits))

def _shared_rounddown(number: CellValue, num_digits: CellValue) -> float:
    """Round a number down, raising on Excel coercion errors."""
    return raise_if_sentinel_float(rounddown_number(number, num_digits))

def _shared_search(find_text: CellValue, within_text: CellValue, start_num: CellValue=1) -> int:
    """Return the position of `find_text` in `within_text`, raising on Excel errors."""
    return raise_if_sentinel_int(search_text(find_text, within_text, start_num))

def _shared_stdev(*args: CellValue) -> float:
    """Return sample standard deviation, raising on Excel errors."""
    return raise_if_sentinel_float(stdev_cells(*args))

def _core_sub(left: FormulaValue, right: FormulaValue, *, snap_near_zero: bool=False) -> FormulaValue:
    return _xl_arithmetic('-', left, right, snap_near_zero=snap_near_zero)

def _shared_substitute(text: CellValue, old_text: CellValue, new_text: CellValue, *rest: CellValue) -> str:
    """Replace occurrences of `old_text` with `new_text`, raising on Excel errors."""
    if not rest:
        return raise_if_sentinel_str(substitute_text(text, old_text, new_text))
    if len(rest) == 1:
        return raise_if_sentinel_str(substitute_text(text, old_text, new_text, rest[0]))
    return raise_if_sentinel_str(substitute_text(text, old_text, new_text, 0))

def _shared_sumif(range_values: CellValue, criteria: CellValue, sum_range: CellValue | None=None) -> float:
    """Return the sum of cells matching criteria, raising on Excel errors."""
    return raise_if_sentinel_float(sumif_cells(range_values, criteria, sum_range))

def _shared_sumifs(sum_range: CellValue, *criteria_pairs: CellValue) -> float:
    """Return the sum of cells matching every criteria pair, raising on Excel errors."""
    return raise_if_sentinel_float(sumifs_cells(sum_range, *criteria_pairs))

def _shared_text(value: CellValue, format_text: CellValue) -> str:
    """Format a value as text, raising on Excel errors."""
    return raise_if_sentinel_str(text_format(value, format_text))

def _shared_trim(text: CellValue) -> str:
    """Remove leading, trailing, and repeated ASCII spaces, raising on Excel errors."""
    return raise_if_sentinel_str(trim_text(text))

def _shared_upper(text: CellValue) -> str:
    """Return uppercase text, raising on Excel errors."""
    return raise_if_sentinel_str(upper_text(text))

def xlookup_cells(lookup_value: object, lookup_array: object, return_array: object, if_not_found: object=None, match_mode: object=0, search_mode: object=1) -> object:
    """Excel XLOOKUP.

    `match_mode` is `0` (exact), `-1` / `1` (exact, else the next smaller /
    larger value in Excel's number < text < logical order) or `2` (wildcard).
    `search_mode` `-1` scans last-to-first; the binary modes `2` / `-2` assume
    sorted keys, where a forward scan finds the same match.
    """
    if isinstance(lookup_value, CoreXlError):
        return lookup_value
    mm = to_number(cast(CellValue, match_mode))
    if isinstance(mm, CoreXlError):
        return mm
    sm = to_number(cast(CellValue, search_mode))
    if isinstance(sm, CoreXlError):
        return sm
    mm_i = int(mm)
    sm_i = int(sm)
    if mm_i not in (-1, 0, 1, 2):
        return CoreXlError.VALUE
    if sm_i not in (1, -1, 2, -2):
        return CoreXlError.VALUE
    keys = Grid.wrap(lookup_array)
    vals = Grid.wrap(return_array)
    if keys is None or vals is None:
        return CoreXlError.VALUE
    if keys.size != vals.size:
        return CoreXlError.VALUE
    idxs = range(keys.size - 1, -1, -1) if sm_i == -1 else range(keys.size)
    for i in idxs:
        if _exact_match(lookup_value, keys.at_flat(i), wildcards=mm_i == 2):
            return vals.at_flat(i)
    if mm_i in (-1, 1):
        target = excel_compare_key(cast(CellValue, _as_scalar(lookup_value)))
        best: int | None = None
        best_key: tuple[int, float | str | bool] | None = None
        for i in idxs:
            cell = _as_scalar(keys.at_flat(i))
            if cell is None or isinstance(cell, CoreXlError):
                continue
            key = excel_compare_key(cast(CellValue, cell))
            smaller = _key_before(key, target) and (best_key is None or _key_before(best_key, key))
            larger = _key_before(target, key) and (best_key is None or _key_before(key, best_key))
            if mm_i == -1 and smaller or (mm_i == 1 and larger):
                best, best_key = (i, key)
        if best is not None:
            return vals.at_flat(best)
    return CoreXlError.NA if if_not_found is None else if_not_found

def _shared_xlookup(lookup_value: CellValue, lookup_array: CellValue, return_array: CellValue, if_not_found: CellValue=None, match_mode: CellValue=0, search_mode: CellValue=1) -> CellValue:
    return _raise_if_error(xlookup_cells(lookup_value, lookup_array, return_array, if_not_found, match_mode, search_mode))

def year_of_date(*args: object) -> int | CoreXlError:
    """Return the year (1900..9999) of an Excel date (Excel `YEAR`)."""
    return _extract_date_part(args, 0)

def _shared_year(*args: object) -> int:
    """Return the year of an Excel date serial or `date`/`datetime`, raising on Excel errors."""
    return raise_if_sentinel_int(year_of_date(*args))

def _column_letter(index: int) -> str:
    """Return worksheet column letters for a 1-based column index."""
    letters = ''
    while index > 0:
        index, remainder = divmod(index - 1, 26)
        letters = chr(ord('A') + remainder) + letters
    return letters

SharedXlError = XlErrorException

_SelectedT = TypeVar("_SelectedT")

XL_ERROR_CODES = frozenset(
    {
        "#VALUE!",
        "#REF!",
        "#DIV/0!",
        "#N/A",
        "#NAME?",
        "#NUM!",
        "#NULL!",
    }
)


class XlError(Exception):
    """Excel error value raised as a Python exception."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def is_error(value: object) -> TypeGuard[str]:
    """True when `value` is an Excel error code string."""
    return isinstance(value, str) and value in XL_ERROR_CODES


@overload
def as_measure(value: object, dtype: Literal["float"] = "float") -> float | str: ...


@overload
def as_measure(value: object, dtype: Literal["int"]) -> int | str: ...


@overload
def as_measure(value: object, dtype: Literal["str"]) -> str | int | float | bool: ...


@overload
def as_measure(value: object, dtype: Literal["bool"]) -> bool | str: ...


@overload
def as_measure(value: object, dtype: Literal["datetime"]) -> datetime | str: ...


def as_measure(value: object, dtype: str = "float") -> int | float | str | bool | datetime | None:
    """Coerce a helper result to a measure: number or cached text.

    Operators still raise `XlError`. Series-member boundaries catch that and
    store `err.code` here so a `#REF!` cell does not abort the rest of a series.
    Non-numeric cached strings (`n/a`, `..`) pass through as measures.
    Blank cells (`None`) stay `None`.

    Overloads narrow the return by `dtype`: the default `float` path is
    `float | str` so generated `list[float | str]` accumulators type-check.
    A `str` measure keeps Excel numbers and bools so `INDEX(...)=1` on a
    string-dtyped computed 0/1 series stays numeric, matching the evaluator.
    """
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, XlError):
        return value.code
    if dtype == "int":
        if isinstance(value, bool):
            return int(value)
        if isinstance(value, int):
            return value
        if isinstance(value, float):
            return int(value)
        raise TypeError(f"cannot coerce {type(value).__name__} to int measure")
    if dtype == "str":
        if isinstance(value, bool | int | float):
            return value
        return str(value)
    if dtype == "bool":
        return bool(value)
    if dtype == "datetime":
        if isinstance(value, datetime):
            return value
        if isinstance(value, date):
            return datetime(value.year, value.month, value.day)
        raise TypeError(f"cannot coerce {type(value).__name__} to datetime measure")
    if isinstance(value, bool):
        return float(value)
    if isinstance(value, int | float):
        return float(value)
    raise TypeError(f"cannot coerce {type(value).__name__} to float measure")


def _raise_stored_error(value: _SelectedT) -> _SelectedT:
    """Raise a stored code or core error sentinel without scanning a grid."""
    if is_error(value):
        raise XlError(str(value))
    return value


def _raise_stored_errors_in(value: object) -> None:
    """Re-raise stored error-code measures in scalars, sequences, and views."""
    if isinstance(value, Range):
        for item in value.iter_values():
            _raise_stored_error(item)
        return
    if isinstance(value, str) or not isinstance(value, Sequence):
        _raise_stored_error(value)
        return
    for item in value:
        _raise_stored_errors_in(item)


def _as_core_cells(value: object) -> CellValue:
    """Convert stored error-code measures to core sentinels for shared helpers."""
    if isinstance(value, str):
        converted = CoreXlError.from_text(value)
        return converted if converted is not None else value
    if isinstance(value, Sequence):
        return cast(CellValue, [_as_core_cells(item) for item in value])
    return cast(CellValue, value)


def _adapt_core(value: object) -> object:
    """Raise `XlError` when `core` returned a sentinel."""
    if isinstance(value, CoreXlError):
        raise XlError(value.value)
    return value


def _as_formula(value: object) -> FormulaValue:
    """Narrow a generated-code operand to a `core` formula value."""
    return cast(FormulaValue, value)


def _arith_operand(value: object) -> FormulaValue:
    """Prepare an arithmetic operand for `core`.

    Blank cells (`None`) stay `None` so `to_number` coerces them to `0`. Empty
    text (`""`) is left as text so arithmetic raises `#VALUE!` (Excel / #420).
    """
    _raise_stored_error(value)
    return _as_formula(value)


def _as_number(value: object) -> float:
    """Coerce `value` via core `to_number`, re-raising stored error codes."""
    number = to_number(_arith_operand(value))
    if isinstance(number, CoreXlError):
        raise XlError(number.value)
    return float(number)


def xl_add(left: object, right: object, *, snap_near_zero: bool = False) -> object:
    """Excel `+` via `core.operators.xl_add`."""
    return _adapt_core(
        _core_add(_arith_operand(left), _arith_operand(right), snap_near_zero=snap_near_zero)
    )


def xl_concat(left: object, right: object) -> object:
    """Excel `&` with shared blank, boolean, number, and error semantics."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_concat(_as_formula(left), _as_formula(right)))


def xl_sub(left: object, right: object, *, snap_near_zero: bool = False) -> object:
    """Excel `-` via `core.operators.xl_sub`."""
    return _adapt_core(
        _core_sub(_arith_operand(left), _arith_operand(right), snap_near_zero=snap_near_zero)
    )


def xl_mul(left: object, right: object) -> object:
    """Excel `*` via `core.operators.xl_mul`."""
    return _adapt_core(_core_mul(_arith_operand(left), _arith_operand(right)))


def xl_div(numerator: object, denominator: object) -> object:
    """Excel `/` via `core.operators.xl_div`."""
    return _adapt_core(_core_div(_arith_operand(numerator), _arith_operand(denominator)))


def xl_pow(left: object, right: object) -> object:
    """Excel `^` via `core.operators.xl_pow`."""
    return _adapt_core(_core_pow(_arith_operand(left), _arith_operand(right)))


def xl_neg(value: object) -> object:
    """Excel unary `-` via `core.operators.xl_neg`."""
    return _adapt_core(_core_neg(_arith_operand(value)))


def xl_pos(value: object) -> object:
    """Excel unary `+` via `core.operators.xl_pos`."""
    return _adapt_core(_core_pos(_arith_operand(value)))


def xl_eq(left: object, right: object) -> object:
    """Excel `=` via `core.operators.xl_eq`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_eq(_as_formula(left), _as_formula(right)))


def xl_ne(left: object, right: object) -> object:
    """Excel `<>` via `core.operators.xl_ne`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_ne(_as_formula(left), _as_formula(right)))


def xl_lt(left: object, right: object) -> object:
    """Excel `<` via `core.operators.xl_lt`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_lt(_as_formula(left), _as_formula(right)))


def xl_gt(left: object, right: object) -> object:
    """Excel `>` via `core.operators.xl_gt`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_gt(_as_formula(left), _as_formula(right)))


def xl_le(left: object, right: object) -> object:
    """Excel `<=` via `core.operators.xl_le`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_le(_as_formula(left), _as_formula(right)))


def xl_ge(left: object, right: object) -> object:
    """Excel `>=` via `core.operators.xl_ge`."""
    _raise_stored_error(left)
    _raise_stored_error(right)
    return _adapt_core(_core_ge(_as_formula(left), _as_formula(right)))


OPERATOR_TABLE = {
    "+": xl_add,
    "-": xl_sub,
    "*": xl_mul,
    "/": xl_div,
    "^": xl_pow,
    "=": xl_eq,
    "<>": xl_ne,
    "<": xl_lt,
    ">": xl_gt,
    "<=": xl_le,
    ">=": xl_ge,
    "-u": xl_neg,
    "+u": xl_pos,
}


def xl_bool(value: object) -> bool:
    """Coerce an `IF` condition with Excel boolean rules.

    `to_bool("")` is `False` (evaluator / `to_bool`), not Excel's `#VALUE!`.
    Non-boolean text such as `"nope"` raises `#VALUE!`.
    """
    _raise_stored_error(value)
    result = _adapt_core(to_bool(_as_formula(value)))
    assert isinstance(result, bool), f"IF condition returned {type(result).__name__}"
    return result


def xl_exp(*args: object) -> object:
    """Excel `EXP` via `core.math_funcs.exp_number`."""
    for arg in args:
        _raise_stored_error(arg)
    return _adapt_core(exp_number(*cast(tuple[CellValue, ...], args)))


def xl_normdist(*args: object) -> object:
    """Excel `NORMDIST` via `core.math_funcs.normdist_value`.

    Cumulative `TRUE` or `1` is the CDF. A non-positive standard deviation
    raises `#NUM!`.
    """
    for arg in args:
        _raise_stored_error(arg)
    if len(args) != 4:
        raise XlError("#VALUE!")
    return _adapt_core(normdist_value(*cast(tuple[CellValue, ...], args)))


def xl_abs(*args: object) -> object:
    """Excel `ABS` via `core.math_funcs.abs_number`."""
    for arg in args:
        _raise_stored_error(arg)
    return _adapt_core(abs_number(*cast(tuple[CellValue, ...], args)))


def xl_value(*args: object) -> object:
    """Excel `VALUE` via `core.text_funcs.value_from_text`."""
    for arg in args:
        _raise_stored_error(arg)
    if len(args) != 1:
        raise XlError("#VALUE!")
    return _adapt_core(value_from_text(cast(CellValue, args[0])))


def xl_sum(*args: object) -> object:
    """Excel `SUM` via `core.math_funcs.sum_cells`."""
    for arg in args:
        _raise_stored_errors_in(arg)
    return _adapt_core(sum_cells(*(_as_core_cells(arg) for arg in args)))


def xl_average(*args: object) -> object:
    """Excel `AVERAGE` via `core.math_funcs.average_cells`."""
    for arg in args:
        _raise_stored_errors_in(arg)
    return _adapt_core(average_cells(*(_as_core_cells(arg) for arg in args)))


def xl_min(*args: object) -> object:
    """Excel `MIN` via `core.math_funcs.min_cells`."""
    for arg in args:
        _raise_stored_errors_in(arg)
    return _adapt_core(min_cells(*(_as_core_cells(arg) for arg in args)))


def xl_max(*args: object) -> object:
    """Excel `MAX` via `core.math_funcs.max_cells`."""
    for arg in args:
        _raise_stored_errors_in(arg)
    return _adapt_core(max_cells(*(_as_core_cells(arg) for arg in args)))


def _core_error_condition(value: object) -> object:
    """Convert stored error-code measures in an `IF` condition to core sentinels."""
    if isinstance(value, Range):
        nrows, ncols = value.shape

        def resolve(row: int, column: int) -> FormulaValue:
            cell = value.value_at(row, column)
            if is_error(cell):
                return CoreXlError(str(cell))
            return cell

        return Range("", 1, 1, nrows, ncols, lambda _address: None, _coord_resolver=resolve)
    return _as_core_cells(value)


def xl_if(cond: object, then_value: object, else_value: object = False) -> object:
    """Excel `IF` via `core.logic_funcs.logical_if` (scalar or element-wise)."""
    if isinstance(cond, str) or not isinstance(cond, (Range, Sequence)):
        _raise_stored_error(cond)
        return _raise_stored_error(logical_if(cond, then_value, else_value))
    return _raise_stored_error(logical_if(_core_error_condition(cond), then_value, else_value))


def xl_and(*args: object) -> object:
    """Excel `AND` via `core.logic_funcs.logical_and`."""
    return _adapt_core(logical_and(*(_as_core_cells(arg) for arg in args)))


def xl_or(*args: object) -> object:
    """Excel `OR` via `core.logic_funcs.logical_or`."""
    return _adapt_core(logical_or(*(_as_core_cells(arg) for arg in args)))


def xl_not(arg: object) -> object:
    """Excel `NOT` via `core.logic_funcs.logical_not`."""
    return _adapt_core(logical_not(_as_core_cells(arg)))


def xl_sumproduct(*args: object) -> object:
    """Excel `SUMPRODUCT` via `core.sumproduct.sumproduct_cells`."""
    for arg in args:
        _raise_stored_errors_in(arg)
    return _adapt_core(sumproduct_cells(*(_as_core_cells(arg) for arg in args)))


def xl_choose(index: object, *choices: _SelectedT) -> _SelectedT:
    """Excel `CHOOSE`: 1-based selection over already-evaluated arguments."""
    position = int(_as_number(index))
    if position < 1 or position > len(choices):
        raise XlError("#VALUE!")
    return _raise_stored_error(choices[position - 1])


def xl_choose_lazy(index: object, *choices: Callable[[], object]) -> object:
    """Select one CHOOSE branch before evaluating its workbook expression."""
    selected = int(xl_choose(index, *range(len(choices))))
    return _raise_stored_error(choices[selected]())


def xl_choose_range(index: object, cells: Range) -> object:
    """Select the `index`-th cell of a one-row or one-column view, as `CHOOSE` lists it."""
    rows, cols = cells.shape
    selected = int(xl_choose(index, *range(rows * cols)))
    return _raise_stored_error(cells.value_at(selected // cols + 1, selected % cols + 1))


def xl_lookup_cell(measure: object, workbook: object) -> object:
    """Return `measure`, restoring `workbook`'s Excel type after dtype coercion.

    INDEX/MATCH tables still read the bound series so `overrides` apply. A
    string measure that is only `str(workbook)`, or a numeric `0`/`1` measure
    coerced from a workbook bool, is the series dtype hiding a worksheet value;
    Excel lookups return the worksheet type.
    """
    if (
        isinstance(workbook, bool)
        and not isinstance(measure, bool)
        and isinstance(measure, int | float)
        and measure == float(workbook)
    ):
        return workbook
    if measure == workbook and isinstance(measure, bool) == isinstance(workbook, bool):
        return measure
    if isinstance(measure, str) and measure == str(workbook):
        return workbook
    return measure


def _as_native_grid(natives: object, height: int, width: int) -> tuple[tuple[object, ...], ...]:
    """Interpret `natives` as a `height` by `width` row-major grid."""
    if isinstance(natives, str) or not isinstance(natives, Sequence):
        raise TypeError("natives must be a nested sequence")
    rows = list(natives)
    if height == 1 and width == len(rows) and (not rows or not isinstance(rows[0], Sequence)):
        return (tuple(rows),)
    grid: list[tuple[object, ...]] = []
    for row in rows:
        if isinstance(row, str) or not isinstance(row, Sequence):
            grid.append((row,))
        else:
            grid.append(tuple(row))
    if len(grid) != height or any(len(row) != width for row in grid):
        got = f"{len(grid)}x{len(grid[0]) if grid else 0}"
        raise ValueError(f"natives shape {got} != {height}x{width}")
    return tuple(grid)


def xl_typed_range(values: Range, natives: object) -> Range:
    """Apply `xl_lookup_cell` to each cell of `values` using `natives`.

    `natives` is a row-major nested sequence matching `values.shape`.
    """
    height, width = values.shape
    grid = _as_native_grid(natives, height, width)

    def resolve(row: int, column: int) -> FormulaValue:
        try:
            cell = values.cell(row, column)
        except SharedXlError as exc:
            raise XlError(str(exc.code)) from exc
        return cast(
            FormulaValue,
            xl_lookup_cell(_raise_stored_error(cell), grid[row - 1][column - 1]),
        )

    return Range("", 1, 1, height, width, lambda address: None, _coord_resolver=resolve)


def xl_index(array: object, row_num: object = None, col_num: object = None) -> object:
    """Excel `INDEX` via `core.lookup_funcs.index_cells`."""
    if row_num is not None:
        _raise_stored_error(row_num)
    if col_num is not None:
        _raise_stored_error(col_num)
    return _raise_stored_error(index_cells(array, row_num, col_num))


def xl_match(lookup: object, lookup_array: object, match_type: object = 1) -> int:
    """Excel `MATCH` via `core.lookup_funcs.match_cells`."""
    _raise_stored_error(lookup)
    result = match_cells(lookup, _shared_operand(lookup_array), _as_core_cells(match_type))
    adapted = _adapt_core(result)
    if not isinstance(adapted, int | float):
        raise TypeError(f"MATCH returned {type(adapted).__name__}")
    return int(adapted)


def xl_vlookup(
    lookup: object,
    table_array: object,
    col_index_num: object,
    range_lookup: object = True,
) -> object:
    """Excel `VLOOKUP` via `core.lookup_funcs.vlookup_cells`."""
    _raise_stored_error(lookup)
    _raise_stored_error(col_index_num)
    _raise_stored_error(range_lookup)
    return _raise_stored_error(
        vlookup_cells(lookup, _shared_operand(table_array), col_index_num, range_lookup)
    )


def _call_shared(function: Callable[..., object], *args: object) -> object:
    """Translate the shared runtime's exception channel at the export boundary."""
    try:
        return function(*args)
    except SharedXlError as exc:
        raise XlError(exc.code.value) from exc


def _shared_value(function: Callable[..., object], *args: object) -> object:
    """Pass scalar and range values to a shared worksheet function."""
    return _call_shared(function, *(_shared_operand(arg) for arg in args))


def _shared_operand(value: object) -> object:
    """Preserve error cells for each shared function to consume or propagate."""
    if isinstance(value, str):
        return CoreXlError(value) if is_error(value) else value
    if isinstance(value, Range):
        nrows, ncols = value.shape

        def resolve(row: int, col: int) -> FormulaValue:
            try:
                cell = value.value_at(row, col)
            except XlError as exc:
                return CoreXlError(exc.code)
            return cast(FormulaValue, _shared_operand(cell))

        return Range("", 1, 1, nrows, ncols, lambda _address: None, _coord_resolver=resolve)
    if isinstance(value, Sequence):
        return tuple(_shared_operand(item) for item in value)
    return value


def _shared_thunk(value: Callable[[], object]) -> Callable[[], object]:
    """Expose stored or raised inverted-tree errors to a shared lazy consumer."""

    def evaluate() -> object:
        try:
            result = value()
            _raise_stored_error(result)
            return result
        except XlError as exc:
            raise SharedXlError(CoreXlError(exc.code)) from exc

    return evaluate


def xl_iferror(value: Callable[[], object], fallback: Callable[[], object]) -> object:
    """Evaluate IFERROR lazily with shared error-consumer semantics."""
    return _call_shared(_shared_iferror, _shared_thunk(value), _shared_thunk(fallback))


def xl_ifna(value: Callable[[], object], fallback: Callable[[], object]) -> object:
    """Evaluate IFNA lazily, catching only NA errors."""
    return _call_shared(_shared_ifna, _shared_thunk(value), _shared_thunk(fallback))


def xl_iserror(value: Callable[[], object]) -> object:
    """Inspect an expression for errors without propagating them."""
    return _call_shared(_shared_iserror, _shared_thunk(value))


def xl_isna(value: Callable[[], object]) -> object:
    """Inspect an expression for an NA error."""
    return _call_shared(_shared_isna, _shared_thunk(value))


def xl_isblank(value: Callable[[], object]) -> object:
    """Inspect an expression for a blank using shared semantics."""
    return _call_shared(_shared_isblank, _shared_thunk(value))


def xl_isnumber(value: Callable[[], object]) -> object:
    """Inspect a possibly failing expression for a numeric value."""
    return _call_shared(_shared_isnumber, _shared_thunk(value))


def xl_istext(value: Callable[[], object]) -> object:
    """Inspect a possibly failing expression for a text value."""
    return _call_shared(_shared_istext, _shared_thunk(value))


def xl_npv(*args: object) -> object:
    """Compute NPV with the shared financial implementation."""
    return _shared_value(_shared_npv, *args)


def xl_rank(*args: object) -> object:
    """Compute RANK with the shared statistical implementation."""
    return _shared_value(_shared_rank, *args)


def xl_large(*args: object) -> object:
    """Compute LARGE with the shared statistical implementation."""
    return _shared_value(_shared_large, *args)


def xl_stdev(*args: object) -> object:
    """Compute STDEV with the shared statistical implementation."""
    return _shared_value(_shared_stdev, *args)


def xl_count(*args: object) -> object:
    """Count numeric values with the shared COUNT implementation."""
    return _shared_value(_shared_count, *args)


def xl_averageif(*args: object) -> object:
    """Compute AVERAGEIF with the shared criteria implementation."""
    return _shared_value(_shared_averageif, *args)


def xl_countif(*args: object) -> object:
    """Compute COUNTIF with the shared criteria implementation."""
    return _shared_value(_shared_countif, *args)


def xl_sumif(*args: object) -> object:
    """Compute SUMIF with the shared criteria implementation."""
    return _shared_value(_shared_sumif, *args)


def _eval_criteria_operand(value: object) -> object:
    """Evaluate a criteria thunk or plain value, preserving raised errors as sentinels."""
    if callable(value):
        try:
            result = cast("Callable[[], object]", value)()
        except XlError as exc:
            return CoreXlError(exc.code)
        return _shared_operand(result)
    return _shared_operand(value)


def xl_sumifs(*args: object) -> object:
    """Compute SUMIFS with the shared criteria implementation."""
    resolved = tuple(
        _eval_criteria_operand(arg) if index > 0 and index % 2 == 0 else _shared_operand(arg)
        for index, arg in enumerate(args)
    )
    return _call_shared(_shared_sumifs, *resolved)


def xl_round(*args: object) -> object:
    """Round numbers with the shared Excel implementation."""
    return _shared_value(_shared_round, *args)


def xl_rounddown(*args: object) -> object:
    """Round toward zero with the shared Excel implementation."""
    return _shared_value(_shared_rounddown, *args)


def xl_numbervalue(*args: object) -> object:
    """Parse numeric text with the shared Excel implementation."""
    return _shared_value(_shared_numbervalue, *args)


def xl_text(*args: object) -> object:
    """Format a value as text with the shared Excel implementation."""
    return _shared_value(_shared_text, *args)


def xl_left(*args: object) -> object:
    """Extract leading text with the shared Excel implementation."""
    return _shared_value(_shared_left, *args)


def xl_right(*args: object) -> object:
    """Extract trailing text with the shared Excel implementation."""
    return _shared_value(_shared_right, *args)


def xl_mid(*args: object) -> object:
    """Extract a substring with the shared Excel implementation."""
    return _shared_value(_shared_mid, *args)


def xl_concatenate(*args: object) -> object:
    """Concatenate text values with the shared Excel implementation."""
    return _shared_value(_shared_concatenate, *args)


def xl_lower(*args: object) -> object:
    """Convert text to lowercase with the shared Excel implementation."""
    return _shared_value(_shared_lower, *args)


def xl_upper(*args: object) -> object:
    """Convert text to uppercase with the shared Excel implementation."""
    return _shared_value(_shared_upper, *args)


def xl_trim(*args: object) -> object:
    """Trim leading, trailing, and repeated ASCII spaces with the shared Excel implementation."""
    return _shared_value(_shared_trim, *args)


def xl_len(*args: object) -> object:
    """Return text character length with the shared Excel implementation."""
    return _shared_value(_shared_len, *args)


def xl_search(*args: object) -> object:
    """Find text with the shared Excel SEARCH implementation."""
    return _shared_value(_shared_search, *args)


def xl_substitute(*args: object) -> object:
    """Replace substrings with the shared Excel implementation."""
    return _shared_value(_shared_substitute, *args)


def xl_hlookup(*args: object) -> object:
    """Look up a horizontal table with shared Excel semantics."""
    return _shared_value(_shared_hlookup, *args)


def xl_lookup(*args: object) -> object:
    """Look up a vector or table with shared Excel semantics."""
    return _shared_value(_shared_lookup, *args)


def xl_xlookup(*args: object) -> object:
    """Look up corresponding arrays with shared Excel semantics."""
    return _shared_value(_shared_xlookup, *args)


def xl_year(*args: object) -> object:
    """Return the year of an Excel date with the shared Excel implementation."""
    return _shared_value(_shared_year, *args)


def xl_month(*args: object) -> object:
    """Return the month of an Excel date with the shared Excel implementation."""
    return _shared_value(_shared_month, *args)


def xl_day(*args: object) -> object:
    """Return the day of an Excel date with the shared Excel implementation."""
    return _shared_value(_shared_day, *args)


def xl_at(values: Sequence[_SelectedT], index: object) -> _SelectedT:
    """Return `values[index]` (0-based), raising `#VALUE!` when out of range.

    `index` is coerced with core `to_number` and truncated toward zero.
    """
    position = int(_as_number(index))
    if position < 0 or position >= len(values):
        raise XlError("#VALUE!")
    return _raise_stored_error(values[position])


def xl_raise(code: str) -> NoReturn:
    """Raise `XlError(code)` from generated expression position."""
    raise XlError(code)
