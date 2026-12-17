"""One coherent LIC-style fill for differential parity.

Values are round, in-bounds, and Ghana-like in magnitude (millions of USD,
unit interest rates, percent REER). They are generated from a compact spec
rather than copied cell-by-cell from the template snapshot.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import yaml
from excel_grapher.core.address_keys import parse_address
from excel_grapher.series_bindings.ranges import expand_data_range, series_data_ranges
from fastpyxl.utils.cell import column_index_from_string, coordinate_from_string

_BINDINGS = Path(__file__).resolve().parents[2] / "bindings"
_INPUT3_YEAR0_COL = 11  # K
_INPUT3_YEAR0 = 2011

INPUT_COUNTRY = "'Input 1 - Basics'!C7"
INPUT_FIRST_PROJECTION_YEAR = "'Input 1 - Basics'!C18"


@dataclass(frozen=True)
class FilledLicSpec:
    """Compact economist-facing knobs; grids are expanded from bindings."""

    country: str = "Ghana"
    first_projection_year: int = 2024
    discount_rate: float = 0.05
    debt_definition: str = "Residency-based"
    reer_overvaluation: float = 10.0
    tailored_tests_enabled: str = "Off"
    gdp_usd_at_2023: float = 45_000.0
    real_gdp_at_2023: float = 36_000.0
    real_growth: float = 0.055
    deflator_growth: float = 0.025
    us_deflator_at_2023: float = 111.0
    fx_eop_at_2023: float = 4.2
    fx_pa_to_eop: float = 0.95
    fx_depreciation: float = 0.06
    revenue_and_grants_to_gdp: float = 0.18
    grants_to_gdp: float = 0.03
    primary_exp_to_gdp: float = 0.19
    exports_to_gdp: float = 0.40
    imports_to_gdp: float = 0.48
    current_account_to_gdp: float = -0.06
    transfers_to_gdp: float = 0.04
    fdi_to_gdp: float = 0.05
    ppg_mlt_usd_at_2023: float = 18_000.0
    ppg_st_usd_at_2023: float = 150.0
    ppg_interest_to_mlt: float = 0.032
    domestic_lc_residents: float = 12_000.0
    domestic_fx_residents: float = 2_000.0
    domestic_lc_nonresidents: float = 1_000.0
    domestic_fx_nonresidents: float = 500.0


def _grow(base: float, rate: float, year: int, *, base_year: int = 2023) -> float:
    return base * (1.0 + rate) ** (year - base_year)


def _nominal_growth(spec: FilledLicSpec) -> float:
    return (1.0 + spec.real_growth) * (1.0 + spec.deflator_growth) - 1.0


def _bindings_dir() -> Path:
    module_path = Path(__file__).resolve()
    exported_bindings = module_path.parents[1] / "bindings"
    if exported_bindings.is_dir():
        return exported_bindings
    return _BINDINGS


@cache
def _input_series_by_id(bindings_dir: Path) -> dict[str, dict[str, Any]]:
    by_id: dict[str, dict[str, Any]] = {}
    for path in sorted(bindings_dir.glob("*.bindings.yaml")):
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
        for entry in document["series"]:
            if "input" not in entry:
                continue
            by_id[str(entry["id"])] = entry
    return by_id


def _year_for_input3_column(column: str) -> int:
    return _INPUT3_YEAR0 + column_index_from_string(column) - _INPUT3_YEAR0_COL


# Current account / transfers / FDI bindings include K:M (2011-13) and X (2024),
# but those cells are not Chart Data graph leaves, so they have no compute_*
# counterpart. Skip them to keep exported-library input symmetry.
_OFF_GRAPH_INPUT3_COLUMNS: dict[str, frozenset[str]] = {
    "input3_input_3_macro_current_account": frozenset({"K", "L", "M", "X"}),
    "input3_input_3_macro_current_transfers_net": frozenset({"K", "L", "M", "X"}),
    "input3_input_3_macro_foreign_direct_investment": frozenset({"K", "L", "M", "X"}),
}


def _fill_time_series(
    writes: dict[str, Any],
    series_id: str,
    value_for_year: Callable[[int], float],
    *,
    bindings_dir: Path,
    year_for_column: Callable[[str], int] = _year_for_input3_column,
) -> None:
    skip_columns = _OFF_GRAPH_INPUT3_COLUMNS.get(series_id, frozenset())
    entry = _input_series_by_id(bindings_dir)[series_id]
    for spec in series_data_ranges(entry):
        for address in expand_data_range(spec):
            _sheet, a1 = parse_address(address)
            column, _row = coordinate_from_string(a1)
            if column in skip_columns:
                continue
            writes[address] = value_for_year(year_for_column(column))


def _ratio_of_gdp(spec: FilledLicSpec, ratio: float) -> Callable[[int], float]:
    growth = _nominal_growth(spec)

    def value(year: int) -> float:
        return ratio * _grow(spec.gdp_usd_at_2023, growth, year)

    return value


def filled_lic_writes(
    spec: FilledLicSpec | None = None,
    *,
    bindings_dir: Path | None = None,
) -> dict[str, Any]:
    """Excel address → value map for the filled LIC scenario."""
    spec = spec or FilledLicSpec()
    resolved_bindings = (bindings_dir or _bindings_dir()).resolve()
    writes: dict[str, Any] = {
        INPUT_COUNTRY: spec.country,
        INPUT_FIRST_PROJECTION_YEAR: spec.first_projection_year,
        "'Input 1 - Basics'!C25": spec.discount_rate,
        "'Input 1 - Basics'!C33": spec.debt_definition,
        "'Input 1 - Basics'!C31": spec.reer_overvaluation,
        "'Input 6 - Tailored Tests'!C6": spec.tailored_tests_enabled,
    }
    _fill_macro(writes, spec, bindings_dir=resolved_bindings)
    _fill_debt_stocks(writes, spec, bindings_dir=resolved_bindings)
    _fill_external_financing(writes, bindings_dir=resolved_bindings)
    _fill_domestic_financing(writes, bindings_dir=resolved_bindings)
    return writes


def _fill_macro(
    writes: dict[str, Any], spec: FilledLicSpec, *, bindings_dir: Path
) -> None:
    growth = _nominal_growth(spec)
    _fill_time_series(
        writes,
        "input3_input_3_macro_gross_domestic_product_us_dollars",
        lambda year: _grow(spec.gdp_usd_at_2023, growth, year),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_real_gross_domestic_product",
        lambda year: _grow(spec.real_gdp_at_2023, spec.real_growth, year),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_u_s_deflator",
        lambda year: _grow(spec.us_deflator_at_2023, spec.deflator_growth, year),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p",
        lambda year: _grow(spec.fx_eop_at_2023, spec.fx_depreciation, year),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_national_currency_per_u_s_dollar_p_a",
        lambda year: (
            spec.fx_pa_to_eop * _grow(spec.fx_eop_at_2023, spec.fx_depreciation, year)
        ),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_government_revenue_and_grants",
        _ratio_of_gdp(spec, spec.revenue_and_grants_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_government_grants",
        _ratio_of_gdp(spec, spec.grants_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "in3_macro_government_primary_expenditures_this_used_be",
        _ratio_of_gdp(spec, spec.primary_exp_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_current_account",
        _ratio_of_gdp(spec, spec.current_account_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_exports_of_goods_and_services",
        _ratio_of_gdp(spec, spec.exports_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number",
        _ratio_of_gdp(spec, spec.imports_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_current_transfers_net",
        _ratio_of_gdp(spec, spec.transfers_to_gdp),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_macro_foreign_direct_investment",
        _ratio_of_gdp(spec, spec.fdi_to_gdp),
        bindings_dir=bindings_dir,
    )


def _fill_debt_stocks(
    writes: dict[str, Any], spec: FilledLicSpec, *, bindings_dir: Path
) -> None:
    _fill_time_series(
        writes,
        "input3_input_3_external_debt_ppg_mlt_external_debt_outstanding",
        lambda year: spec.ppg_mlt_usd_at_2023,
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_external_debt_ppg_st_external_debt_outstanding",
        lambda year: max(50.0, spec.ppg_st_usd_at_2023 * (0.90 ** (year - 2023))),
        bindings_dir=bindings_dir,
    )
    _fill_time_series(
        writes,
        "input3_input_3_external_debt_ppg_external_debt_interest_due",
        lambda year: spec.ppg_interest_to_mlt * spec.ppg_mlt_usd_at_2023,
        bindings_dir=bindings_dir,
    )
    domestic = {
        136: spec.domestic_lc_residents,
        138: spec.domestic_fx_residents,
        161: spec.domestic_lc_nonresidents,
        163: spec.domestic_fx_nonresidents,
    }
    for spec_range in series_data_ranges(
        _input_series_by_id(bindings_dir)[
            "input3_domestic_outstanding_of_existing_debt"
        ]
    ):
        for address in expand_data_range(spec_range):
            _sheet, a1 = parse_address(address)
            _column, row = coordinate_from_string(a1)
            writes[address] = domestic[row]


def _fill_external_financing(writes: dict[str, Any], *, bindings_dir: Path) -> None:
    q4 = "'Input 4 - External Financing'"
    writes.update(
        {
            f"{q4}!F10": 0.0025,
            f"{q4}!G10": 5,
            f"{q4}!H10": 10,
            f"{q4}!F18": 0.01,
            f"{q4}!G18": 5,
            f"{q4}!H18": 30,
            f"{q4}!F38": 0.085,
            f"{q4}!G38": 3,
            f"{q4}!H38": 10,
            f"{q4}!F45": 0.10,
        }
    )
    for spec in series_data_ranges(
        _input_series_by_id(bindings_dir)["input4_disbursements"]
    ):
        if spec.endswith("L18:Q18"):
            for address in expand_data_range(spec):
                writes[address] = 150.0


def _fill_domestic_financing(writes: dict[str, Any], *, bindings_dir: Path) -> None:
    q5 = "'Input 5 - Local-debt Financing'"
    writes.update(
        {
            f"{q5}!C10": 0,
            f"{q5}!D10": 1,
            f"{q5}!C16": 1,
            f"{q5}!D16": 2,
            f"{q5}!C17": 3,
            f"{q5}!D17": 5,
            f"{q5}!C18": 6,
            f"{q5}!D18": 10,
            f"{q5}!C20": 1,
            f"{q5}!D20": 2,
            f"{q5}!C21": 3,
            f"{q5}!D21": 5,
            f"{q5}!C22": 6,
            f"{q5}!D22": 10,
        }
    )
    rates = {
        10: 0.10,
        12: 0.18,
        13: 0.05,
        16: 0.15,
        17: 0.15,
        18: 0.15,
        20: 0.08,
        21: 0.08,
        22: 0.08,
    }
    for spec in series_data_ranges(
        _input_series_by_id(bindings_dir)["input5_interest_rate_on_domestic_debt"]
    ):
        for address in expand_data_range(spec):
            _sheet, a1 = parse_address(address)
            _column, row = coordinate_from_string(a1)
            writes[address] = rates[row]
    shares = {89: 0.50, 90: 0.30, 91: 0.20}
    for column in ("C", "D", "E", "F"):
        for row, share in shares.items():
            writes[f"{q5}!{column}{row}"] = share
