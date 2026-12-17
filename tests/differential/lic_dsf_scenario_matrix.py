"""Starter graph-oracle scenario matrix for the LIC-DSF IDA21 workbook.

Keep this sweep small: workbook defaults plus a few single-axis shocks on
graph **leaf** inputs that are already public series, plus one filled
LIC-style country path. Expand with Input 6 factorials once that path is green.
"""

from __future__ import annotations

import importlib
from collections.abc import Mapping
from functools import cache
from pathlib import Path
from types import ModuleType
from typing import Any

import yaml
from excel_grapher.core.address_keys import parse_address
from excel_grapher.series_bindings.ranges import expand_data_range, series_data_ranges
from fastpyxl.utils.cell import (
    column_index_from_string,
    coordinate_from_string,
    get_column_letter,
)

from .differential_types import Axis, AxisPoint, Scenario

_BINDINGS = Path(__file__).resolve().parents[2] / "bindings"
_CHART_HEADER_YEAR0 = 2024
_CHART_HEADER_COL0 = "D"

# Input cells — confirmed leaves on the Chart Data extraction graph.
INPUT_CURRENT_YEAR = "'Input 1 - Basics'!C17"
INPUT_FIRST_PROJECTION_YEAR = "'Input 1 - Basics'!C18"
INPUT_DISCOUNT_RATE = "'Input 1 - Basics'!C25"
INPUT_DEBT_DEFINITION = "'Input 1 - Basics'!C33"
# Exact key for F16's VLOOKUP into the two-row IDA NEW Blend terms table.
INPUT_BLEND_VARIANT = "'Input 4 - External Financing'!D16"
INPUT_REER_OVERVALUATION = "'Input 1 - Basics'!C31"
INPUT_TAILORED_TESTS_ENABLED = "'Input 6 - Tailored Tests'!C6"
INPUT_WORKING_LANGUAGE = "START!K10"
INPUT_GROWTH_SHOCK_SD = "'Input 6(optional)-Standard Test'!C17"
INPUT_PRIMARY_BALANCE_SHOCK_SD = "'Input 6(optional)-Standard Test'!C21"
INPUT_EXPORTS_SHOCK_SD = "'Input 6(optional)-Standard Test'!C25"

# Rating scalars still collapse to the most-extreme shock; the SCENARIO×year
# tables below are the per-path points that those ratings hide.
RATING_OUTPUT_CELLS: tuple[tuple[str, str], ...] = (
    ("external_dsa_risk_rating_signal", "'Chart Data'!D10"),
    ("external_dsa_risk_rating_numeric", "'Chart Data'!D11"),
    ("external_baseline_breach", "'Chart Data'!D12"),
    ("external_shock_breach", "'Chart Data'!D13"),
    ("fiscal_risk_rating_signal", "'Chart Data'!I10"),
    ("fiscal_risk_rating_numeric", "'Chart Data'!I11"),
    ("fiscal_baseline_breach", "'Chart Data'!I12"),
    ("fiscal_shock_breach", "'Chart Data'!I13"),
    ("overall_risk_rating_signal", "'Chart Data'!L10"),
    ("overall_risk_rating_numeric", "'Chart Data'!L11"),
    ("fiscal_space_moderate_risk_signal", "'Chart Data'!D23"),
)

# Most-extreme-shock labels. The rank column can select any stress test, so
# these scalars are part of the Excel comparison, not only the default case.
MX_SHOCK_OUTPUT_CELLS: tuple[tuple[str, str], ...] = (
    ("external_pv_debt_to_gdp_mx_shock", "'Chart Data'!D14"),
    ("external_pv_debt_to_exports_mx_shock", "'Chart Data'!D15"),
    ("external_debt_service_to_exports_mx_shock", "'Chart Data'!D16"),
    ("external_debt_service_to_revenue_mx_shock", "'Chart Data'!D17"),
    ("fiscal_pv_debt_to_gdp_mx_shock", "'Chart Data'!I14"),
)

SHOCK_TABLE_SERIES_IDS: tuple[str, ...] = (
    "chart_output_chart_data_pv_of_debt_to_gdp_ratio_pv_debt_to_gdp",
    "chart_output_chart_data_pv_of_debt_to_revenue_ratio_pv_debt_to_revenue",
    "chart_output_chart_data_debt_service_to_revenue_ratio_debt_service_to_revenue",
    "chart_output_chart_data_debt_service_to_gdp_ratio_debt_service_gdp_ratio",
)


# Template value of Input 1!C18. Input 3's year-header formulas follow this
# cell, so a later projection year moves the current-account labels.
TEMPLATE_FIRST_PROJECTION_YEAR = 2024
PROJECTION_AXIS_SCENARIO_ID = "projection_axis_2025"
CURRENT_ACCOUNT_INPUT_ID = "input3_input_3_macro_current_account"

# Realism 1 public vintage-year headers are formulas anchored on Input 1!C17.
VINTAGE_YEAR_SERIES_ID = "realism1_public_vintage_years"
_VINTAGE_YEAR_ROW = 155
_VINTAGE_YEAR0 = 2017
_VINTAGE_COL0 = 8  # H
_VINTAGE_YEAR_COUNT = 18


def projection_axis_shift(scenario: Scenario) -> int:
    """Years to slide Input 3 current-account labels for this scenario.

    The scalar first-projection-year shock leaves those labels on the template
    snapshot. ``projection_axis_2025`` is the case that moves them.
    """
    if scenario.id != PROJECTION_AXIS_SCENARIO_ID:
        return 0
    raw = scenario.inputs.get(INPUT_FIRST_PROJECTION_YEAR)
    if raw is None:
        return 0
    return int(raw) - TEMPLATE_FIRST_PROJECTION_YEAR


def build_axes() -> tuple[Axis, ...]:
    """Axis-organized starter sweep for graph-oracle parity."""
    from .lic_dsf_filled_scenario import filled_lic_writes

    return (
        Axis(
            name="baseline",
            points=(
                AxisPoint(
                    label="workbook_defaults",
                    scenario=Scenario(id="baseline", inputs={}),
                ),
            ),
        ),
        Axis(
            name="filled_lic",
            points=(
                AxisPoint(
                    label="ghana_style_fill",
                    scenario=Scenario(
                        id="filled_lic",
                        inputs=filled_lic_writes(),
                    ),
                ),
            ),
        ),
        Axis(
            name="discount_rate",
            points=(
                AxisPoint(
                    label="discount_4pct",
                    scenario=Scenario(
                        id="discount_rate_0_04",
                        inputs={INPUT_DISCOUNT_RATE: 0.04},
                    ),
                ),
                AxisPoint(
                    label="discount_6pct",
                    scenario=Scenario(
                        id="discount_rate_0_06",
                        inputs={INPUT_DISCOUNT_RATE: 0.06},
                    ),
                ),
            ),
        ),
        Axis(
            name="debt_definition",
            points=(
                AxisPoint(
                    label="currency_based",
                    scenario=Scenario(
                        id="debt_definition_currency_based",
                        inputs={INPUT_DEBT_DEFINITION: "Currency-based"},
                    ),
                ),
            ),
        ),
        # Workbook default is floating. This point is the other exact key.
        Axis(
            name="blend_variant",
            points=(
                AxisPoint(
                    label="fixed",
                    scenario=Scenario(
                        id="blend_variant_fixed",
                        inputs={INPUT_BLEND_VARIANT: "IDA NEW Blend fixed"},
                    ),
                ),
            ),
        ),
        Axis(
            name="tailored_tests",
            points=(
                AxisPoint(
                    label="tailored_off",
                    scenario=Scenario(
                        id="tailored_tests_off",
                        inputs={INPUT_TAILORED_TESTS_ENABLED: "Off"},
                    ),
                ),
            ),
        ),
        Axis(
            name="reer_overvaluation",
            points=(
                AxisPoint(
                    label="reer_0",
                    scenario=Scenario(
                        id="reer_overvaluation_0",
                        inputs={INPUT_REER_OVERVALUATION: 0},
                    ),
                ),
                AxisPoint(
                    label="reer_40",
                    scenario=Scenario(
                        id="reer_overvaluation_40",
                        inputs={INPUT_REER_OVERVALUATION: 40},
                    ),
                ),
            ),
        ),
        Axis(
            name="language",
            points=(
                AxisPoint(
                    label="french",
                    scenario=Scenario(
                        id="language_french",
                        inputs={INPUT_WORKING_LANGUAGE: "Français"},
                    ),
                ),
            ),
        ),
        Axis(
            name="first_projection_year",
            points=(
                AxisPoint(
                    label="year_2025",
                    scenario=Scenario(
                        id="first_projection_year_2025",
                        inputs={INPUT_FIRST_PROJECTION_YEAR: 2025},
                    ),
                ),
            ),
        ),
        Axis(
            name="projection_axis",
            points=(
                AxisPoint(
                    label="year_2025",
                    scenario=Scenario(
                        id=PROJECTION_AXIS_SCENARIO_ID,
                        inputs={INPUT_FIRST_PROJECTION_YEAR: 2025},
                    ),
                ),
            ),
        ),
        Axis(
            name="current_year",
            points=(
                AxisPoint(
                    label="year_2025",
                    scenario=Scenario(
                        id="current_year_2025",
                        inputs={INPUT_CURRENT_YEAR: 2025},
                    ),
                ),
            ),
        ),
        # Eight standard deviations of real GDP growth makes Growth the
        # rank-1 stress test on the PV debt-to-GDP and debt-service-to-revenue
        # labels. Eight standard deviations of the primary balance and an
        # export shock of 0 standard deviations makes Primary Balance rank-1
        # on every most-extreme-shock label.
        Axis(
            name="growth_shock",
            points=(
                AxisPoint(
                    label="growth_8sd",
                    scenario=Scenario(
                        id="growth_shock_8sd",
                        inputs={INPUT_GROWTH_SHOCK_SD: 8},
                    ),
                ),
            ),
        ),
        Axis(
            name="primary_balance_shock",
            points=(
                AxisPoint(
                    label="primary_balance_8sd",
                    scenario=Scenario(
                        id="primary_balance_shock_8sd",
                        inputs={
                            INPUT_PRIMARY_BALANCE_SHOCK_SD: 8,
                            INPUT_EXPORTS_SHOCK_SD: 0,
                        },
                    ),
                ),
            ),
        ),
    )


def build_scenarios() -> tuple[Scenario, ...]:
    """Flat view of the starter axes (for harnesses that prefer a tuple)."""
    return tuple(point.scenario for axis in build_axes() for point in axis.points)


def public_vintage_year_labels() -> tuple[tuple[str, str], ...]:
    """Template-year labels for Realism 1 public vintage-year headers."""
    labels: list[tuple[str, str]] = []
    for offset in range(_VINTAGE_YEAR_COUNT):
        year = _VINTAGE_YEAR0 + offset
        column = get_column_letter(_VINTAGE_COL0 + offset)
        address = f"'Realism 1 - Forecast Error'!{column}{_VINTAGE_YEAR_ROW}"
        labels.append((f"{VINTAGE_YEAR_SERIES_ID}[{year}]", address))
    return tuple(labels)


def _scenario_by_row(series: dict[str, Any]) -> dict[int, str]:
    for dimension in series["structure"]["dimensions"]:
        if dimension["id"] == "SCENARIO":
            return {
                int(row): str(name) for name, row in dimension["bind"]["values"].items()
            }
    raise LookupError(f"{series['id']} has no SCENARIO value_map")


@cache
def _shock_table_cell_labels() -> tuple[tuple[str, str], ...]:
    document = yaml.safe_load(
        (_bindings_dir() / "outputs.bindings.yaml").read_text(encoding="utf-8")
    )
    by_id = {str(entry["id"]): entry for entry in document["series"]}
    year0_col = column_index_from_string(_CHART_HEADER_COL0)
    labels: list[tuple[str, str]] = []
    for series_id in SHOCK_TABLE_SERIES_IDS:
        try:
            series = by_id[series_id]
        except KeyError as exc:
            raise LookupError(
                f"outputs.bindings.yaml is missing shock-table series {series_id}"
            ) from exc
        scenario_by_row = _scenario_by_row(series)
        for data_range in series_data_ranges(series):
            for address in expand_data_range(data_range):
                _sheet, a1 = parse_address(address)
                column, row = coordinate_from_string(a1)
                try:
                    scenario = scenario_by_row[row]
                except KeyError as exc:
                    raise LookupError(
                        f"{series_id} range {data_range} includes unbound row {row}"
                    ) from exc
                year = _CHART_HEADER_YEAR0 + (
                    column_index_from_string(column) - year0_col
                )
                labels.append((f"{series_id}[{scenario},{year}]", address))
    return tuple(labels)


def _bindings_dir() -> Path:
    module_path = Path(__file__).resolve()
    exported_bindings = module_path.parents[1] / "bindings"
    if exported_bindings.is_dir():
        return exported_bindings
    return _BINDINGS


def _load_package_data() -> ModuleType:
    """Import the generated ``data`` module in either exported or repo layout."""
    module_path = Path(__file__).resolve()
    candidates = (
        ("lic_dsf_2025_08_12.data", "dist.lic_dsf_2025_08_12.data")
        if (module_path.parents[1] / "fixtures" / "graph_build.meta.json").is_file()
        else ("dist.lic_dsf_2025_08_12.data", "lic_dsf_2025_08_12.data")
    )
    for module_name in candidates:
        try:
            return importlib.import_module(module_name)
        except ModuleNotFoundError as exc:
            if exc.name not in {
                "dist",
                "dist.lic_dsf_2025_08_12",
                "lic_dsf_2025_08_12",
                module_name,
            }:
                raise
    raise ModuleNotFoundError(
        "Could not import lic_dsf_2025_08_12.data or dist.lic_dsf_2025_08_12.data"
    )


@cache
def _realism_and_probability_cell_labels() -> tuple[tuple[str, str], ...]:
    """Template-key labels for all Realism 1–4 and Probability output series."""
    document = yaml.safe_load(
        (_bindings_dir() / "outputs-realism.bindings.yaml").read_text(encoding="utf-8")
    )
    package_data = _load_package_data()
    labels: list[tuple[str, str]] = []
    for entry in document["series"]:
        series_id = str(entry["id"])
        attr = series_id.upper()
        if hasattr(package_data, attr):
            cells_map: Mapping[tuple[Any, ...], str] = getattr(package_data, attr).cells
        elif hasattr(package_data, f"{attr}_CELLS"):
            cells_map = getattr(package_data, f"{attr}_CELLS")
        else:
            raise LookupError(
                f"{package_data.__name__} is missing cell provenance for "
                f"output series {series_id!r}"
            )
        for coord, address in cells_map.items():
            suffix = ",".join(str(value) for value in coord)
            label = f"{series_id}[{suffix}]" if suffix else series_id
            labels.append((label, str(address)))
    return tuple(labels)


def output_cell_labels() -> tuple[tuple[str, str], ...]:
    """``(label, address)`` pairs compared in the graph-oracle sweep."""
    return (
        RATING_OUTPUT_CELLS
        + MX_SHOCK_OUTPUT_CELLS
        + _shock_table_cell_labels()
        + _realism_and_probability_cell_labels()
    )


def inputs_for_excel(scenario: Scenario) -> dict[str, Any]:
    """Scenario inputs are already Excel address → value maps."""
    return dict(scenario.inputs)
