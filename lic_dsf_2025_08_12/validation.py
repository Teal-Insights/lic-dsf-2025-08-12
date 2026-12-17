"""Input schema, domain, and value-map checks for bound Model arguments."""

from __future__ import annotations

from . import data
from .excel import coerce_input_measure, require_input_domain
from .tensor import TensorSchema, UNSET, Unset


def _check_cpia_year_headers(cpia_year_headers: data.CpiaYearHeaders) -> data.CpiaYearHeaders:
    """Validate `cpia_year_headers` before the model reads it."""
    data.CPIA_YEAR_HEADERS.schema.validate(cpia_year_headers)
    cpia_year_headers = coerce_input_measure(
        cpia_year_headers,
        dtype="int",
        series_id="cpia_year_headers",
    )
    for coordinate in data.CPIA_YEAR_HEADERS.required:
        require_input_domain(cpia_year_headers[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="cpia_year_headers" + repr(coordinate))
    return cpia_year_headers


def _check_cpia_ifs_code(cpia_ifs_code: int | str) -> int | str:
    """Validate `cpia_ifs_code` before the model reads it."""
    cpia_ifs_code = coerce_input_measure(cpia_ifs_code, dtype="int", series_id="cpia_ifs_code")
    require_input_domain(cpia_ifs_code, {"between": {"min": 1, "max": 9999}}, series_id="cpia_ifs_code")
    return cpia_ifs_code


def _check_cpia_score_by_year(
    cpia_score_by_year: data.CpiaScoreByYear,
    *,
    schema: TensorSchema | None = None,
) -> data.CpiaScoreByYear:
    """Validate `cpia_score_by_year` before the model reads it."""
    _active_schema = data.CPIA_SCORE_BY_YEAR.schema if schema is None else schema
    _active_schema.validate(cpia_score_by_year)
    cpia_score_by_year = coerce_input_measure(
        cpia_score_by_year,
        dtype="float",
        series_id="cpia_score_by_year",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(cpia_score_by_year[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="cpia_score_by_year" + repr(coordinate))
    return cpia_score_by_year


def _check_blend_ibrd_group_a_pricing(blend_ibrd_group_a_pricing: float | str) -> float | str:
    """Validate `blend_ibrd_group_a_pricing` before the model reads it."""
    blend_ibrd_group_a_pricing = coerce_input_measure(
        blend_ibrd_group_a_pricing,
        dtype="float",
        series_id="blend_ibrd_group_a_pricing",
    )
    require_input_domain(blend_ibrd_group_a_pricing, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="blend_ibrd_group_a_pricing")
    return blend_ibrd_group_a_pricing


def _check_blend_sofr_swap_curve(
    blend_sofr_swap_curve: data.BlendSofrSwapCurve,
) -> data.BlendSofrSwapCurve:
    """Validate `blend_sofr_swap_curve` before the model reads it."""
    data.BLEND_SOFR_SWAP_CURVE.schema.validate(blend_sofr_swap_curve)
    blend_sofr_swap_curve = coerce_input_measure(
        blend_sofr_swap_curve,
        dtype="float",
        series_id="blend_sofr_swap_curve",
    )
    for coordinate in data.BLEND_SOFR_SWAP_CURVE.required:
        require_input_domain(blend_sofr_swap_curve[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="blend_sofr_swap_curve" + repr(coordinate))
    return blend_sofr_swap_curve


def _check_classification_cpia_reported_codes(
    classification_cpia_reported_codes: data.ClassificationCpiaReportedCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationCpiaReportedCodes:
    """Validate `classification_cpia_reported_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_CPIA_REPORTED_CODES.schema if schema is None else schema
    _active_schema.validate(classification_cpia_reported_codes)
    classification_cpia_reported_codes = coerce_input_measure(
        classification_cpia_reported_codes,
        dtype="string",
        series_id="classification_cpia_reported_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_cpia_reported_codes[coordinate], {"enum": frozenset({"CPIA.2000", "CPIA.2001", "CPIA.2002", "CPIA.2003", "CPIA.2004", "CPIA.2005", "CPIA.2006", "CPIA.2007", "CPIA.2008", "CPIA.2009", "CPIA.2010", "CPIA.2011", "CPIA.2012", "CPIA.2013", "CPIA.2014", "CPIA.2015", "CPIA.2016", "CPIA.2017", "CPIA.2018", "CPIA.2019", "CPIA.2020", "CPIA.2021", "CPIA.2022", "CPIA.2023", "CPIA.2024", "CPIA.2025", "CPIA.2026", "CPIA.2027", "CPIA.2028", "CPIA.2029", "CPIA.2030", "CPIA.2031", "CPIA.2032", "CPIA.2033", "CPIA.2034", "CPIA.2035", "CPIA.2036", "CPIA.2037", "CPIA.2038", "CPIA.2039", "CPIA.2040", "CPIA.2041", "CPIA.2042", "CPIA.2043", "CPIA.2044", "CPIA.2045", "CPIA.2046", "CPIA.2047", "CPIA.2048", "CPIA.2049", "CPIA.2050", "CPIA.2051", "CPIA.2052", "CPIA.2053", "CPIA.2054", "CPIA.2055", "CPIA.2056", "CPIA.2057", "CPIA.2058", "CPIA.2059", "CPIA.2060"})}, series_id="classification_cpia_reported_codes" + repr(coordinate))
    return classification_cpia_reported_codes


def _check_classification_cpia_reported_years(
    classification_cpia_reported_years: data.ClassificationCpiaReportedYears,
) -> data.ClassificationCpiaReportedYears:
    """Validate `classification_cpia_reported_years` before the model reads it."""
    data.CLASSIFICATION_CPIA_REPORTED_YEARS.schema.validate(classification_cpia_reported_years)
    classification_cpia_reported_years = coerce_input_measure(
        classification_cpia_reported_years,
        dtype="int",
        series_id="classification_cpia_reported_years",
    )
    for coordinate in data.CLASSIFICATION_CPIA_REPORTED_YEARS.required:
        require_input_domain(classification_cpia_reported_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_cpia_reported_years" + repr(coordinate))
    return classification_cpia_reported_years


def _check_classification_cpia_reported_values(
    classification_cpia_reported_values: data.ClassificationCpiaReportedValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationCpiaReportedValues:
    """Validate `classification_cpia_reported_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_CPIA_REPORTED_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_cpia_reported_values)
    classification_cpia_reported_values = coerce_input_measure(
        classification_cpia_reported_values,
        dtype="float",
        series_id="classification_cpia_reported_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_cpia_reported_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_cpia_reported_values" + repr(coordinate))
    return classification_cpia_reported_values


def _check_classification_growth_reported_codes(
    classification_growth_reported_codes: data.ClassificationGrowthReportedCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationGrowthReportedCodes:
    """Validate `classification_growth_reported_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_GROWTH_REPORTED_CODES.schema if schema is None else schema
    _active_schema.validate(classification_growth_reported_codes)
    classification_growth_reported_codes = coerce_input_measure(
        classification_growth_reported_codes,
        dtype="string",
        series_id="classification_growth_reported_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_growth_reported_codes[coordinate], {"enum": frozenset({"Gr.R.2000", "Gr.R.2001", "Gr.R.2002", "Gr.R.2003", "Gr.R.2004", "Gr.R.2005", "Gr.R.2006", "Gr.R.2007", "Gr.R.2008", "Gr.R.2009", "Gr.R.2010", "Gr.R.2011", "Gr.R.2012", "Gr.R.2013", "Gr.R.2014", "Gr.R.2015", "Gr.R.2016", "Gr.R.2017", "Gr.R.2018", "Gr.R.2019", "Gr.R.2020", "Gr.R.2021", "Gr.R.2022", "Gr.R.2023", "Gr.R.2024", "Gr.R.2025", "Gr.R.2026", "Gr.R.2027", "Gr.R.2028", "Gr.R.2029", "Gr.R.2030", "Gr.R.2031", "Gr.R.2032", "Gr.R.2033", "Gr.R.2034", "Gr.R.2035", "Gr.R.2036", "Gr.R.2037", "Gr.R.2038", "Gr.R.2039", "Gr.R.2040", "Gr.R.2041", "Gr.R.2042", "Gr.R.2043", "Gr.R.2044", "Gr.R.2045", "Gr.R.2046", "Gr.R.2047", "Gr.R.2048", "Gr.R.2049", "Gr.R.2050", "Gr.R.2051", "Gr.R.2052", "Gr.R.2053", "Gr.R.2054", "Gr.R.2055", "Gr.R.2056", "Gr.R.2057", "Gr.R.2058", "Gr.R.2059", "Gr.R.2060"})}, series_id="classification_growth_reported_codes" + repr(coordinate))
    return classification_growth_reported_codes


def _check_classification_growth_reported_years(
    classification_growth_reported_years: data.ClassificationGrowthReportedYears,
) -> data.ClassificationGrowthReportedYears:
    """Validate `classification_growth_reported_years` before the model reads it."""
    data.CLASSIFICATION_GROWTH_REPORTED_YEARS.schema.validate(classification_growth_reported_years)
    classification_growth_reported_years = coerce_input_measure(
        classification_growth_reported_years,
        dtype="int",
        series_id="classification_growth_reported_years",
    )
    for coordinate in data.CLASSIFICATION_GROWTH_REPORTED_YEARS.required:
        require_input_domain(classification_growth_reported_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_growth_reported_years" + repr(coordinate))
    return classification_growth_reported_years


def _check_classification_growth_reported_values(
    classification_growth_reported_values: data.ClassificationGrowthReportedValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationGrowthReportedValues:
    """Validate `classification_growth_reported_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_GROWTH_REPORTED_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_growth_reported_values)
    classification_growth_reported_values = coerce_input_measure(
        classification_growth_reported_values,
        dtype="float",
        series_id="classification_growth_reported_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_growth_reported_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_growth_reported_values" + repr(coordinate))
    return classification_growth_reported_values


def _check_classification_growth_actual_codes(
    classification_growth_actual_codes: data.ClassificationGrowthActualCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationGrowthActualCodes:
    """Validate `classification_growth_actual_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_GROWTH_ACTUAL_CODES.schema if schema is None else schema
    _active_schema.validate(classification_growth_actual_codes)
    classification_growth_actual_codes = coerce_input_measure(
        classification_growth_actual_codes,
        dtype="string",
        series_id="classification_growth_actual_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_growth_actual_codes[coordinate], {"enum": frozenset({"Gr.A.2000", "Gr.A.2001", "Gr.A.2002", "Gr.A.2003", "Gr.A.2004", "Gr.A.2005", "Gr.A.2006", "Gr.A.2007", "Gr.A.2008", "Gr.A.2009", "Gr.A.2010", "Gr.A.2011", "Gr.A.2012", "Gr.A.2013", "Gr.A.2014", "Gr.A.2015", "Gr.A.2016", "Gr.A.2017", "Gr.A.2018", "Gr.A.2019", "Gr.A.2020", "Gr.A.2021", "Gr.A.2022", "Gr.A.2023", "Gr.A.2024", "Gr.A.2025", "Gr.A.2026", "Gr.A.2027", "Gr.A.2028", "Gr.A.2029", "Gr.A.2030", "Gr.A.2031", "Gr.A.2032", "Gr.A.2033", "Gr.A.2034", "Gr.A.2035", "Gr.A.2036", "Gr.A.2037", "Gr.A.2038", "Gr.A.2039", "Gr.A.2040", "Gr.A.2041", "Gr.A.2042", "Gr.A.2043", "Gr.A.2044", "Gr.A.2045", "Gr.A.2046", "Gr.A.2047", "Gr.A.2048", "Gr.A.2049", "Gr.A.2050", "Gr.A.2051", "Gr.A.2052", "Gr.A.2053", "Gr.A.2054", "Gr.A.2055", "Gr.A.2056", "Gr.A.2057", "Gr.A.2058", "Gr.A.2059", "Gr.A.2060"})}, series_id="classification_growth_actual_codes" + repr(coordinate))
    return classification_growth_actual_codes


def _check_classification_growth_actual_years(
    classification_growth_actual_years: data.ClassificationGrowthActualYears,
) -> data.ClassificationGrowthActualYears:
    """Validate `classification_growth_actual_years` before the model reads it."""
    data.CLASSIFICATION_GROWTH_ACTUAL_YEARS.schema.validate(classification_growth_actual_years)
    classification_growth_actual_years = coerce_input_measure(
        classification_growth_actual_years,
        dtype="int",
        series_id="classification_growth_actual_years",
    )
    for coordinate in data.CLASSIFICATION_GROWTH_ACTUAL_YEARS.required:
        require_input_domain(classification_growth_actual_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_growth_actual_years" + repr(coordinate))
    return classification_growth_actual_years


def _check_classification_growth_actual_values(
    classification_growth_actual_values: data.ClassificationGrowthActualValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationGrowthActualValues:
    """Validate `classification_growth_actual_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_GROWTH_ACTUAL_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_growth_actual_values)
    classification_growth_actual_values = coerce_input_measure(
        classification_growth_actual_values,
        dtype="float",
        series_id="classification_growth_actual_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_growth_actual_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_growth_actual_values" + repr(coordinate))
    return classification_growth_actual_values


def _check_classification_reserves_reported_codes(
    classification_reserves_reported_codes: data.ClassificationReservesReportedCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationReservesReportedCodes:
    """Validate `classification_reserves_reported_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_RESERVES_REPORTED_CODES.schema if schema is None else schema
    _active_schema.validate(classification_reserves_reported_codes)
    classification_reserves_reported_codes = coerce_input_measure(
        classification_reserves_reported_codes,
        dtype="string",
        series_id="classification_reserves_reported_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_reserves_reported_codes[coordinate], {"enum": frozenset({"Res.R.2000", "Res.R.2001", "Res.R.2002", "Res.R.2003", "Res.R.2004", "Res.R.2005", "Res.R.2006", "Res.R.2007", "Res.R.2008", "Res.R.2009", "Res.R.2010", "Res.R.2011", "Res.R.2012", "Res.R.2013", "Res.R.2014", "Res.R.2015", "Res.R.2016", "Res.R.2017", "Res.R.2018", "Res.R.2019", "Res.R.2020", "Res.R.2021", "Res.R.2022", "Res.R.2023", "Res.R.2024", "Res.R.2025", "Res.R.2026", "Res.R.2027", "Res.R.2028", "Res.R.2029", "Res.R.2030", "Res.R.2031", "Res.R.2032", "Res.R.2033", "Res.R.2034", "Res.R.2035", "Res.R.2036", "Res.R.2037", "Res.R.2038", "Res.R.2039", "Res.R.2040", "Res.R.2041", "Res.R.2042", "Res.R.2043", "Res.R.2044", "Res.R.2045", "Res.R.2046", "Res.R.2047", "Res.R.2048", "Res.R.2049", "Res.R.2050", "Res.R.2051", "Res.R.2052", "Res.R.2053", "Res.R.2054", "Res.R.2055", "Res.R.2056", "Res.R.2057", "Res.R.2058", "Res.R.2059", "Res.R.2060"})}, series_id="classification_reserves_reported_codes" + repr(coordinate))
    return classification_reserves_reported_codes


def _check_classification_reserves_reported_years(
    classification_reserves_reported_years: data.ClassificationReservesReportedYears,
) -> data.ClassificationReservesReportedYears:
    """Validate `classification_reserves_reported_years` before the model reads it."""
    data.CLASSIFICATION_RESERVES_REPORTED_YEARS.schema.validate(classification_reserves_reported_years)
    classification_reserves_reported_years = coerce_input_measure(
        classification_reserves_reported_years,
        dtype="int",
        series_id="classification_reserves_reported_years",
    )
    for coordinate in data.CLASSIFICATION_RESERVES_REPORTED_YEARS.required:
        require_input_domain(classification_reserves_reported_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_reserves_reported_years" + repr(coordinate))
    return classification_reserves_reported_years


def _check_classification_reserves_reported_values(
    classification_reserves_reported_values: data.ClassificationReservesReportedValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationReservesReportedValues:
    """Validate `classification_reserves_reported_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_RESERVES_REPORTED_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_reserves_reported_values)
    classification_reserves_reported_values = coerce_input_measure(
        classification_reserves_reported_values,
        dtype="float",
        series_id="classification_reserves_reported_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_reserves_reported_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_reserves_reported_values" + repr(coordinate))
    return classification_reserves_reported_values


def _check_classification_reserves_actual_codes(
    classification_reserves_actual_codes: data.ClassificationReservesActualCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationReservesActualCodes:
    """Validate `classification_reserves_actual_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_RESERVES_ACTUAL_CODES.schema if schema is None else schema
    _active_schema.validate(classification_reserves_actual_codes)
    classification_reserves_actual_codes = coerce_input_measure(
        classification_reserves_actual_codes,
        dtype="string",
        series_id="classification_reserves_actual_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_reserves_actual_codes[coordinate], {"enum": frozenset({"Res.A.2000", "Res.A.2001", "Res.A.2002", "Res.A.2003", "Res.A.2004", "Res.A.2005", "Res.A.2006", "Res.A.2007", "Res.A.2008", "Res.A.2009", "Res.A.2010", "Res.A.2011", "Res.A.2012", "Res.A.2013", "Res.A.2014", "Res.A.2015", "Res.A.2016", "Res.A.2017", "Res.A.2018", "Res.A.2019", "Res.A.2020", "Res.A.2021", "Res.A.2022", "Res.A.2023", "Res.A.2024", "Res.A.2025", "Res.A.2026", "Res.A.2027", "Res.A.2028", "Res.A.2029", "Res.A.2030", "Res.A.2031", "Res.A.2032", "Res.A.2033", "Res.A.2034", "Res.A.2035", "Res.A.2036", "Res.A.2037", "Res.A.2038", "Res.A.2039", "Res.A.2040", "Res.A.2041", "Res.A.2042", "Res.A.2043", "Res.A.2044", "Res.A.2045", "Res.A.2046", "Res.A.2047", "Res.A.2048", "Res.A.2049", "Res.A.2050", "Res.A.2051", "Res.A.2052", "Res.A.2053", "Res.A.2054", "Res.A.2055", "Res.A.2056", "Res.A.2057", "Res.A.2058", "Res.A.2059", "Res.A.2060"})}, series_id="classification_reserves_actual_codes" + repr(coordinate))
    return classification_reserves_actual_codes


def _check_classification_reserves_actual_years(
    classification_reserves_actual_years: data.ClassificationReservesActualYears,
) -> data.ClassificationReservesActualYears:
    """Validate `classification_reserves_actual_years` before the model reads it."""
    data.CLASSIFICATION_RESERVES_ACTUAL_YEARS.schema.validate(classification_reserves_actual_years)
    classification_reserves_actual_years = coerce_input_measure(
        classification_reserves_actual_years,
        dtype="int",
        series_id="classification_reserves_actual_years",
    )
    for coordinate in data.CLASSIFICATION_RESERVES_ACTUAL_YEARS.required:
        require_input_domain(classification_reserves_actual_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_reserves_actual_years" + repr(coordinate))
    return classification_reserves_actual_years


def _check_classification_reserves_actual_values(
    classification_reserves_actual_values: data.ClassificationReservesActualValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationReservesActualValues:
    """Validate `classification_reserves_actual_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_RESERVES_ACTUAL_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_reserves_actual_values)
    classification_reserves_actual_values = coerce_input_measure(
        classification_reserves_actual_values,
        dtype="float",
        series_id="classification_reserves_actual_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_reserves_actual_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_reserves_actual_values" + repr(coordinate))
    return classification_reserves_actual_values


def _check_classification_remittances_reported_codes(
    classification_remittances_reported_codes: data.ClassificationRemittancesReportedCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationRemittancesReportedCodes:
    """Validate `classification_remittances_reported_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_REMITTANCES_REPORTED_CODES.schema if schema is None else schema
    _active_schema.validate(classification_remittances_reported_codes)
    classification_remittances_reported_codes = coerce_input_measure(
        classification_remittances_reported_codes,
        dtype="string",
        series_id="classification_remittances_reported_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_remittances_reported_codes[coordinate], {"enum": frozenset({"Rem.R.2000", "Rem.R.2001", "Rem.R.2002", "Rem.R.2003", "Rem.R.2004", "Rem.R.2005", "Rem.R.2006", "Rem.R.2007", "Rem.R.2008", "Rem.R.2009", "Rem.R.2010", "Rem.R.2011", "Rem.R.2012", "Rem.R.2013", "Rem.R.2014", "Rem.R.2015", "Rem.R.2016", "Rem.R.2017", "Rem.R.2018", "Rem.R.2019", "Rem.R.2020", "Rem.R.2021", "Rem.R.2022", "Rem.R.2023", "Rem.R.2024", "Rem.R.2025", "Rem.R.2026", "Rem.R.2027", "Rem.R.2028", "Rem.R.2029", "Rem.R.2030", "Rem.R.2031", "Rem.R.2032", "Rem.R.2033", "Rem.R.2034", "Rem.R.2035", "Rem.R.2036", "Rem.R.2037", "Rem.R.2038", "Rem.R.2039", "Rem.R.2040", "Rem.R.2041", "Rem.R.2042", "Rem.R.2043", "Rem.R.2044", "Rem.R.2045", "Rem.R.2046", "Rem.R.2047", "Rem.R.2048", "Rem.R.2049", "Rem.R.2050", "Rem.R.2051", "Rem.R.2052", "Rem.R.2053", "Rem.R.2054", "Rem.R.2055", "Rem.R.2056", "Rem.R.2057", "Rem.R.2058", "Rem.R.2059", "Rem.R.2060"})}, series_id="classification_remittances_reported_codes" + repr(coordinate))
    return classification_remittances_reported_codes


def _check_classification_remittances_reported_years(
    classification_remittances_reported_years: data.ClassificationRemittancesReportedYears,
) -> data.ClassificationRemittancesReportedYears:
    """Validate `classification_remittances_reported_years` before the model reads it."""
    data.CLASSIFICATION_REMITTANCES_REPORTED_YEARS.schema.validate(classification_remittances_reported_years)
    classification_remittances_reported_years = coerce_input_measure(
        classification_remittances_reported_years,
        dtype="int",
        series_id="classification_remittances_reported_years",
    )
    for coordinate in data.CLASSIFICATION_REMITTANCES_REPORTED_YEARS.required:
        require_input_domain(classification_remittances_reported_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_remittances_reported_years" + repr(coordinate))
    return classification_remittances_reported_years


def _check_classification_remittances_reported_values(
    classification_remittances_reported_values: data.ClassificationRemittancesReportedValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationRemittancesReportedValues:
    """Validate `classification_remittances_reported_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_REMITTANCES_REPORTED_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_remittances_reported_values)
    classification_remittances_reported_values = coerce_input_measure(
        classification_remittances_reported_values,
        dtype="float",
        series_id="classification_remittances_reported_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_remittances_reported_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_remittances_reported_values" + repr(coordinate))
    return classification_remittances_reported_values


def _check_classification_remittances_actual_codes(
    classification_remittances_actual_codes: data.ClassificationRemittancesActualCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationRemittancesActualCodes:
    """Validate `classification_remittances_actual_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_REMITTANCES_ACTUAL_CODES.schema if schema is None else schema
    _active_schema.validate(classification_remittances_actual_codes)
    classification_remittances_actual_codes = coerce_input_measure(
        classification_remittances_actual_codes,
        dtype="string",
        series_id="classification_remittances_actual_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_remittances_actual_codes[coordinate], {"enum": frozenset({"Rem.A.2000", "Rem.A.2001", "Rem.A.2002", "Rem.A.2003", "Rem.A.2004", "Rem.A.2005", "Rem.A.2006", "Rem.A.2007", "Rem.A.2008", "Rem.A.2009", "Rem.A.2010", "Rem.A.2011", "Rem.A.2012", "Rem.A.2013", "Rem.A.2014", "Rem.A.2015", "Rem.A.2016", "Rem.A.2017", "Rem.A.2018", "Rem.A.2019", "Rem.A.2020", "Rem.A.2021", "Rem.A.2022", "Rem.A.2023", "Rem.A.2024", "Rem.A.2025", "Rem.A.2026", "Rem.A.2027", "Rem.A.2028", "Rem.A.2029", "Rem.A.2030", "Rem.A.2031", "Rem.A.2032", "Rem.A.2033", "Rem.A.2034", "Rem.A.2035", "Rem.A.2036", "Rem.A.2037", "Rem.A.2038", "Rem.A.2039", "Rem.A.2040", "Rem.A.2041", "Rem.A.2042", "Rem.A.2043", "Rem.A.2044", "Rem.A.2045", "Rem.A.2046", "Rem.A.2047", "Rem.A.2048", "Rem.A.2049", "Rem.A.2050", "Rem.A.2051", "Rem.A.2052", "Rem.A.2053", "Rem.A.2054", "Rem.A.2055", "Rem.A.2056", "Rem.A.2057", "Rem.A.2058", "Rem.A.2059", "Rem.A.2060"})}, series_id="classification_remittances_actual_codes" + repr(coordinate))
    return classification_remittances_actual_codes


def _check_classification_remittances_actual_years(
    classification_remittances_actual_years: data.ClassificationRemittancesActualYears,
) -> data.ClassificationRemittancesActualYears:
    """Validate `classification_remittances_actual_years` before the model reads it."""
    data.CLASSIFICATION_REMITTANCES_ACTUAL_YEARS.schema.validate(classification_remittances_actual_years)
    classification_remittances_actual_years = coerce_input_measure(
        classification_remittances_actual_years,
        dtype="int",
        series_id="classification_remittances_actual_years",
    )
    for coordinate in data.CLASSIFICATION_REMITTANCES_ACTUAL_YEARS.required:
        require_input_domain(classification_remittances_actual_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_remittances_actual_years" + repr(coordinate))
    return classification_remittances_actual_years


def _check_classification_remittances_actual_values(
    classification_remittances_actual_values: data.ClassificationRemittancesActualValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationRemittancesActualValues:
    """Validate `classification_remittances_actual_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_REMITTANCES_ACTUAL_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_remittances_actual_values)
    classification_remittances_actual_values = coerce_input_measure(
        classification_remittances_actual_values,
        dtype="float",
        series_id="classification_remittances_actual_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_remittances_actual_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_remittances_actual_values" + repr(coordinate))
    return classification_remittances_actual_values


def _check_classification_world_growth_reported_codes(
    classification_world_growth_reported_codes: data.ClassificationWorldGrowthReportedCodes,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationWorldGrowthReportedCodes:
    """Validate `classification_world_growth_reported_codes` before the model reads it."""
    _active_schema = data.CLASSIFICATION_WORLD_GROWTH_REPORTED_CODES.schema if schema is None else schema
    _active_schema.validate(classification_world_growth_reported_codes)
    classification_world_growth_reported_codes = coerce_input_measure(
        classification_world_growth_reported_codes,
        dtype="string",
        series_id="classification_world_growth_reported_codes",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_world_growth_reported_codes[coordinate], {"enum": frozenset({"WGr.2000", "WGr.2001", "WGr.2002", "WGr.2003", "WGr.2004", "WGr.2005", "WGr.2006", "WGr.2007", "WGr.2008", "WGr.2009", "WGr.2010", "WGr.2011", "WGr.2012", "WGr.2013", "WGr.2014", "WGr.2015", "WGr.2016", "WGr.2017", "WGr.2018", "WGr.2019", "WGr.2020", "WGr.2021", "WGr.2022", "WGr.2023", "WGr.2024", "WGr.2025", "WGr.2026", "WGr.2027", "WGr.2028", "WGr.2029", "WGr.2030", "WGr.2031", "WGr.2032", "WGr.2033", "WGr.2034", "WGr.2035", "WGr.2036", "WGr.2037", "WGr.2038", "WGr.2039", "WGr.2040", "WGr.2041", "WGr.2042", "WGr.2043", "WGr.2044", "WGr.2045", "WGr.2046", "WGr.2047", "WGr.2048", "WGr.2049", "WGr.2050", "WGr.2051", "WGr.2052", "WGr.2053", "WGr.2054", "WGr.2055", "WGr.2056", "WGr.2057", "WGr.2058", "WGr.2059", "WGr.2060"})}, series_id="classification_world_growth_reported_codes" + repr(coordinate))
    return classification_world_growth_reported_codes


def _check_classification_world_growth_reported_years(
    classification_world_growth_reported_years: data.ClassificationWorldGrowthReportedYears,
) -> data.ClassificationWorldGrowthReportedYears:
    """Validate `classification_world_growth_reported_years` before the model reads it."""
    data.CLASSIFICATION_WORLD_GROWTH_REPORTED_YEARS.schema.validate(classification_world_growth_reported_years)
    classification_world_growth_reported_years = coerce_input_measure(
        classification_world_growth_reported_years,
        dtype="int",
        series_id="classification_world_growth_reported_years",
    )
    for coordinate in data.CLASSIFICATION_WORLD_GROWTH_REPORTED_YEARS.required:
        require_input_domain(classification_world_growth_reported_years[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="classification_world_growth_reported_years" + repr(coordinate))
    return classification_world_growth_reported_years


def _check_classification_world_growth_reported_values(
    classification_world_growth_reported_values: data.ClassificationWorldGrowthReportedValues,
    *,
    schema: TensorSchema | None = None,
) -> data.ClassificationWorldGrowthReportedValues:
    """Validate `classification_world_growth_reported_values` before the model reads it."""
    _active_schema = data.CLASSIFICATION_WORLD_GROWTH_REPORTED_VALUES.schema if schema is None else schema
    _active_schema.validate(classification_world_growth_reported_values)
    classification_world_growth_reported_values = coerce_input_measure(
        classification_world_growth_reported_values,
        dtype="float",
        series_id="classification_world_growth_reported_values",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(classification_world_growth_reported_values[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_world_growth_reported_values" + repr(coordinate))
    return classification_world_growth_reported_values


def _check_classification_ifs_code(classification_ifs_code: int | str) -> int | str:
    """Validate `classification_ifs_code` before the model reads it."""
    classification_ifs_code = coerce_input_measure(
        classification_ifs_code,
        dtype="int",
        series_id="classification_ifs_code",
    )
    require_input_domain(classification_ifs_code, {"between": {"min": 1, "max": 9999}}, series_id="classification_ifs_code")
    return classification_ifs_code


def _check_classification_iso_alpha3(classification_iso_alpha3: str) -> str:
    """Validate `classification_iso_alpha3` before the model reads it."""
    classification_iso_alpha3 = coerce_input_measure(
        classification_iso_alpha3,
        dtype="string",
        series_id="classification_iso_alpha3",
    )
    require_input_domain(classification_iso_alpha3, {"enum": frozenset({"AFG", "BDI", "BEN", "BFA", "BGD", "BTN", "CAF", "CIV", "CMR", "COD", "COG", "COM", "CPV", "DJI", "DMA", "ERI", "ETH", "FSM", "GHA", "GIN", "GMB", "GNB", "GRD", "GUY", "HND", "HTI", "KEN", "KGZ", "KHM", "KIR", "LAO", "LBR", "LCA", "LSO", "MDA", "MDG", "MDV", "MHL", "MLI", "MMR", "MOZ", "MRT", "MWI", "NER", "NIC", "NPL", "PNG", "RWA", "SDN", "SEN", "SLB", "SLE", "SOM", "SSD", "STP", "TCD", "TGO", "TJK", "TLS", "TON", "TUV", "TZA", "UGA", "UZB", "VCT", "VUT", "WSM", "YEM", "ZMB", "ZWE"})}, series_id="classification_iso_alpha3")
    return classification_iso_alpha3


def _check_classification_country_name(classification_country_name: str) -> str:
    """Validate `classification_country_name` before the model reads it."""
    classification_country_name = coerce_input_measure(
        classification_country_name,
        dtype="string",
        series_id="classification_country_name",
    )
    require_input_domain(classification_country_name, {"enum": frozenset({"Cote d'Ivoire", "Afghanistan", "Bangladesh", "Benin", "Bhutan", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Central African Republic", "Chad", "Comoros", "Congo, DR", "Congo, Republic of", "Djibouti", "Dominica", "Eritrea", "Ethiopia", "Gambia, The", "Ghana", "Grenada", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Kenya", "Kiribati", "Kyrgyz Republic", "Lao PDR", "Lesotho", "Liberia", "Madagascar", "Malawi", "Maldives", "Mali", "Marshall Islands", "Mauritania", "Micronesia", "Moldova", "Mozambique", "Myanmar", "Nepal", "Nicaragua", "Niger", "Papua New Guinea", "Rwanda", "Samoa", "Sao Tome & Principe", "Senegal", "Sierra Leone", "Solomon Islands", "Somalia", "South Sudan", "St. Lucia", "St. Vincent & the Grenadines", "Sudan", "Tajikistan", "Tanzania", "Timor-Leste", "Togo", "Tonga", "Tuvalu", "Uganda", "Uzbekistan", "Vanuatu", "Yemen, Republic of", "Zambia", "Zimbabwe"})}, series_id="classification_country_name")
    return classification_country_name


def _check_classification_classification_final(classification_classification_final: str) -> str:
    """Validate `classification_classification_final` before the model reads it."""
    classification_classification_final = coerce_input_measure(
        classification_classification_final,
        dtype="string",
        series_id="classification_classification_final",
    )
    require_input_domain(classification_classification_final, {"enum": frozenset({"M", "S", "W"})}, series_id="classification_classification_final")
    return classification_classification_final


def _check_classification_classification_current_vintage(
    classification_classification_current_vintage: str,
) -> str:
    """Validate `classification_classification_current_vintage` before the model reads it."""
    classification_classification_current_vintage = coerce_input_measure(
        classification_classification_current_vintage,
        dtype="string",
        series_id="classification_classification_current_vintage",
    )
    require_input_domain(classification_classification_current_vintage, {"enum": frozenset({"M", "S", "W"})}, series_id="classification_classification_current_vintage")
    return classification_classification_current_vintage


def _check_classification_classification_previous_vintage(
    classification_classification_previous_vintage: str,
) -> str:
    """Validate `classification_classification_previous_vintage` before the model reads it."""
    classification_classification_previous_vintage = coerce_input_measure(
        classification_classification_previous_vintage,
        dtype="string",
        series_id="classification_classification_previous_vintage",
    )
    require_input_domain(classification_classification_previous_vintage, {"enum": frozenset({"M", "S", "W"})}, series_id="classification_classification_previous_vintage")
    return classification_classification_previous_vintage


def _check_classification_classification_final_previous(
    classification_classification_final_previous: str,
) -> str:
    """Validate `classification_classification_final_previous` before the model reads it."""
    classification_classification_final_previous = coerce_input_measure(
        classification_classification_final_previous,
        dtype="string",
        series_id="classification_classification_final_previous",
    )
    require_input_domain(classification_classification_final_previous, {"enum": frozenset({"M", "S", "W"})}, series_id="classification_classification_final_previous")
    return classification_classification_final_previous


def _check_classification_current_ci_score_current_vintage(
    classification_current_ci_score_current_vintage: float | str,
) -> float | str:
    """Validate `classification_current_ci_score_current_vintage` before the model reads it."""
    classification_current_ci_score_current_vintage = coerce_input_measure(
        classification_current_ci_score_current_vintage,
        dtype="float",
        series_id="classification_current_ci_score_current_vintage",
    )
    require_input_domain(classification_current_ci_score_current_vintage, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_ci_score_current_vintage")
    return classification_current_ci_score_current_vintage


def _check_classification_current_ci_score_previous_vintage(
    classification_current_ci_score_previous_vintage: float | str,
) -> float | str:
    """Validate `classification_current_ci_score_previous_vintage` before the model reads it."""
    classification_current_ci_score_previous_vintage = coerce_input_measure(
        classification_current_ci_score_previous_vintage,
        dtype="float",
        series_id="classification_current_ci_score_previous_vintage",
    )
    require_input_domain(classification_current_ci_score_previous_vintage, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_ci_score_previous_vintage")
    return classification_current_ci_score_previous_vintage


def _check_classification_current_ci_score_2_vintages_ago(
    classification_current_ci_score_2_vintages_ago: float | str,
) -> float | str:
    """Validate `classification_current_ci_score_2_vintages_ago` before the model reads it."""
    classification_current_ci_score_2_vintages_ago = coerce_input_measure(
        classification_current_ci_score_2_vintages_ago,
        dtype="float",
        series_id="classification_current_ci_score_2_vintages_ago",
    )
    require_input_domain(classification_current_ci_score_2_vintages_ago, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_ci_score_2_vintages_ago")
    return classification_current_ci_score_2_vintages_ago


def _check_classification_current_cpia(classification_current_cpia: float | str) -> float | str:
    """Validate `classification_current_cpia` before the model reads it."""
    classification_current_cpia = coerce_input_measure(
        classification_current_cpia,
        dtype="float",
        series_id="classification_current_cpia",
    )
    require_input_domain(classification_current_cpia, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_cpia")
    return classification_current_cpia


def _check_classification_current_growth(classification_current_growth: float | str) -> float | str:
    """Validate `classification_current_growth` before the model reads it."""
    classification_current_growth = coerce_input_measure(
        classification_current_growth,
        dtype="float",
        series_id="classification_current_growth",
    )
    require_input_domain(classification_current_growth, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_growth")
    return classification_current_growth


def _check_classification_current_reserves(
    classification_current_reserves: float | str,
) -> float | str:
    """Validate `classification_current_reserves` before the model reads it."""
    classification_current_reserves = coerce_input_measure(
        classification_current_reserves,
        dtype="float",
        series_id="classification_current_reserves",
    )
    require_input_domain(classification_current_reserves, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_reserves")
    return classification_current_reserves


def _check_classification_current_remittances(
    classification_current_remittances: float | str,
) -> float | str:
    """Validate `classification_current_remittances` before the model reads it."""
    classification_current_remittances = coerce_input_measure(
        classification_current_remittances,
        dtype="float",
        series_id="classification_current_remittances",
    )
    require_input_domain(classification_current_remittances, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_remittances")
    return classification_current_remittances


def _check_classification_current_world_growth(
    classification_current_world_growth: float | str,
) -> float | str:
    """Validate `classification_current_world_growth` before the model reads it."""
    classification_current_world_growth = coerce_input_measure(
        classification_current_world_growth,
        dtype="float",
        series_id="classification_current_world_growth",
    )
    require_input_domain(classification_current_world_growth, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_current_world_growth")
    return classification_current_world_growth


def _check_classification_growth_memo_primary(
    classification_growth_memo_primary: float | str,
) -> float | str:
    """Validate `classification_growth_memo_primary` before the model reads it."""
    classification_growth_memo_primary = coerce_input_measure(
        classification_growth_memo_primary,
        dtype="float",
        series_id="classification_growth_memo_primary",
    )
    require_input_domain(classification_growth_memo_primary, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_growth_memo_primary")
    return classification_growth_memo_primary


def _check_classification_growth_memo_secondary(
    classification_growth_memo_secondary: float | str,
) -> float | str:
    """Validate `classification_growth_memo_secondary` before the model reads it."""
    classification_growth_memo_secondary = coerce_input_measure(
        classification_growth_memo_secondary,
        dtype="float",
        series_id="classification_growth_memo_secondary",
    )
    require_input_domain(classification_growth_memo_secondary, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_growth_memo_secondary")
    return classification_growth_memo_secondary


def _check_classification_reserves_memo(classification_reserves_memo: float | str) -> float | str:
    """Validate `classification_reserves_memo` before the model reads it."""
    classification_reserves_memo = coerce_input_measure(
        classification_reserves_memo,
        dtype="float",
        series_id="classification_reserves_memo",
    )
    require_input_domain(classification_reserves_memo, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_reserves_memo")
    return classification_reserves_memo


def _check_classification_remittances_memo(
    classification_remittances_memo: float | str,
) -> float | str:
    """Validate `classification_remittances_memo` before the model reads it."""
    classification_remittances_memo = coerce_input_measure(
        classification_remittances_memo,
        dtype="float",
        series_id="classification_remittances_memo",
    )
    require_input_domain(classification_remittances_memo, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_remittances_memo")
    return classification_remittances_memo


def _check_classification_ci_score_2018_oct(
    classification_ci_score_2018_oct: float | str,
) -> float | str:
    """Validate `classification_ci_score_2018_oct` before the model reads it."""
    classification_ci_score_2018_oct = coerce_input_measure(
        classification_ci_score_2018_oct,
        dtype="float",
        series_id="classification_ci_score_2018_oct",
    )
    require_input_domain(classification_ci_score_2018_oct, {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_ci_score_2018_oct")
    return classification_ci_score_2018_oct


def _check_classification_ci_class_2018_oct(classification_ci_class_2018_oct: str) -> str:
    """Validate `classification_ci_class_2018_oct` before the model reads it."""
    classification_ci_class_2018_oct = coerce_input_measure(
        classification_ci_class_2018_oct,
        dtype="string",
        series_id="classification_ci_class_2018_oct",
    )
    require_input_domain(classification_ci_class_2018_oct, {"enum": frozenset({"M", "S", "W"})}, series_id="classification_ci_class_2018_oct")
    return classification_ci_class_2018_oct


def _check_classification_ci_components_share(
    classification_ci_components_share: data.ClassificationCiComponentsShare,
) -> data.ClassificationCiComponentsShare:
    """Validate `classification_ci_components_share` before the model reads it."""
    data.CLASSIFICATION_CI_COMPONENTS_SHARE.schema.validate(classification_ci_components_share)
    classification_ci_components_share = coerce_input_measure(
        classification_ci_components_share,
        dtype="float",
        series_id="classification_ci_components_share",
    )
    for coordinate in data.CLASSIFICATION_CI_COMPONENTS_SHARE.required:
        require_input_domain(classification_ci_components_share[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_ci_components_share" + repr(coordinate))
    return classification_ci_components_share


def _check_classification_ci_components_contribution(
    classification_ci_components_contribution: data.ClassificationCiComponentsContribution,
) -> data.ClassificationCiComponentsContribution:
    """Validate `classification_ci_components_contribution` before the model reads it."""
    data.CLASSIFICATION_CI_COMPONENTS_CONTRIBUTION.schema.validate(classification_ci_components_contribution)
    classification_ci_components_contribution = coerce_input_measure(
        classification_ci_components_contribution,
        dtype="float",
        series_id="classification_ci_components_contribution",
    )
    for coordinate in data.CLASSIFICATION_CI_COMPONENTS_CONTRIBUTION.required:
        require_input_domain(classification_ci_components_contribution[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="classification_ci_components_contribution" + repr(coordinate))
    return classification_ci_components_contribution


def _check_data_rem_year_headers(
    data_rem_year_headers: data.DataRemYearHeaders,
) -> data.DataRemYearHeaders:
    """Validate `data_rem_year_headers` before the model reads it."""
    data.DATA_REM_YEAR_HEADERS.schema.validate(data_rem_year_headers)
    data_rem_year_headers = coerce_input_measure(
        data_rem_year_headers,
        dtype="int",
        series_id="data_rem_year_headers",
    )
    for coordinate in data.DATA_REM_YEAR_HEADERS.required:
        require_input_domain(data_rem_year_headers[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="data_rem_year_headers" + repr(coordinate))
    return data_rem_year_headers


def _check_data_rem_ifs_code(data_rem_ifs_code: int | str) -> int | str:
    """Validate `data_rem_ifs_code` before the model reads it."""
    data_rem_ifs_code = coerce_input_measure(
        data_rem_ifs_code,
        dtype="int",
        series_id="data_rem_ifs_code",
    )
    require_input_domain(data_rem_ifs_code, {"between": {"min": 1, "max": 9999}}, series_id="data_rem_ifs_code")
    return data_rem_ifs_code


def _check_data_rem_by_year(
    data_rem_by_year: data.DataRemByYear,
    *,
    schema: TensorSchema | None = None,
) -> data.DataRemByYear:
    """Validate `data_rem_by_year` before the model reads it."""
    _active_schema = data.DATA_REM_BY_YEAR.schema if schema is None else schema
    _active_schema.validate(data_rem_by_year)
    data_rem_by_year = coerce_input_measure(
        data_rem_by_year,
        dtype="float",
        series_id="data_rem_by_year",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(data_rem_by_year[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="data_rem_by_year" + repr(coordinate))
    return data_rem_by_year


def _check_data_gdpusd_year_headers(
    data_gdpusd_year_headers: data.DataGdpusdYearHeaders,
) -> data.DataGdpusdYearHeaders:
    """Validate `data_gdpusd_year_headers` before the model reads it."""
    data.DATA_GDPUSD_YEAR_HEADERS.schema.validate(data_gdpusd_year_headers)
    data_gdpusd_year_headers = coerce_input_measure(
        data_gdpusd_year_headers,
        dtype="int",
        series_id="data_gdpusd_year_headers",
    )
    for coordinate in data.DATA_GDPUSD_YEAR_HEADERS.required:
        require_input_domain(data_gdpusd_year_headers[coordinate], {"between": {"min": 1990, "max": 2100}}, series_id="data_gdpusd_year_headers" + repr(coordinate))
    return data_gdpusd_year_headers


def _check_data_gdpusd_country_code(data_gdpusd_country_code: int | str) -> int | str:
    """Validate `data_gdpusd_country_code` before the model reads it."""
    data_gdpusd_country_code = coerce_input_measure(
        data_gdpusd_country_code,
        dtype="int",
        series_id="data_gdpusd_country_code",
    )
    require_input_domain(data_gdpusd_country_code, {"between": {"min": 1, "max": 9999}}, series_id="data_gdpusd_country_code")
    return data_gdpusd_country_code


def _check_data_gdpusd_by_year(
    data_gdpusd_by_year: data.DataGdpusdByYear,
    *,
    schema: TensorSchema | None = None,
) -> data.DataGdpusdByYear:
    """Validate `data_gdpusd_by_year` before the model reads it."""
    _active_schema = data.DATA_GDPUSD_BY_YEAR.schema if schema is None else schema
    _active_schema.validate(data_gdpusd_by_year)
    data_gdpusd_by_year = coerce_input_measure(
        data_gdpusd_by_year,
        dtype="float",
        series_id="data_gdpusd_by_year",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(data_gdpusd_by_year[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="data_gdpusd_by_year" + repr(coordinate))
    return data_gdpusd_by_year


def _check_data_gdpusd_ifs_code(data_gdpusd_ifs_code: int | str) -> int | str:
    """Validate `data_gdpusd_ifs_code` before the model reads it."""
    data_gdpusd_ifs_code = coerce_input_measure(
        data_gdpusd_ifs_code,
        dtype="int",
        series_id="data_gdpusd_ifs_code",
    )
    require_input_domain(data_gdpusd_ifs_code, {"between": {"min": 1, "max": 9999}}, series_id="data_gdpusd_ifs_code")
    return data_gdpusd_ifs_code


def _check_input4_interest_rate(
    input4_interest_rate: data.Input4InterestRate,
) -> data.Input4InterestRate:
    """Validate `input4_interest_rate` before the model reads it."""
    data.INPUT4_INTEREST_RATE.schema.validate(input4_interest_rate)
    input4_interest_rate = coerce_input_measure(
        input4_interest_rate,
        dtype="float",
        series_id="input4_interest_rate",
    )
    for coordinate in data.INPUT4_INTEREST_RATE.required:
        require_input_domain(input4_interest_rate[coordinate], {"real_between": {"min": 0, "max": 1}}, series_id="input4_interest_rate" + repr(coordinate))
    return input4_interest_rate


def _check_input4_grace_period(
    input4_grace_period: data.Input4GracePeriod,
) -> data.Input4GracePeriod:
    """Validate `input4_grace_period` before the model reads it."""
    data.INPUT4_GRACE_PERIOD.schema.validate(input4_grace_period)
    input4_grace_period = coerce_input_measure(
        input4_grace_period,
        dtype="int",
        series_id="input4_grace_period",
    )
    for coordinate in data.INPUT4_GRACE_PERIOD.required:
        require_input_domain(input4_grace_period[coordinate], {"between": {"min": 0, "max": 50}}, series_id="input4_grace_period" + repr(coordinate))
    return input4_grace_period


def _check_input4_loan_maturity(
    input4_loan_maturity: data.Input4LoanMaturity,
) -> data.Input4LoanMaturity:
    """Validate `input4_loan_maturity` before the model reads it."""
    data.INPUT4_LOAN_MATURITY.schema.validate(input4_loan_maturity)
    input4_loan_maturity = coerce_input_measure(
        input4_loan_maturity,
        dtype="int",
        series_id="input4_loan_maturity",
    )
    for coordinate in data.INPUT4_LOAN_MATURITY.required:
        require_input_domain(input4_loan_maturity[coordinate], {"between": {"min": 0, "max": 80}}, series_id="input4_loan_maturity" + repr(coordinate))
    return input4_loan_maturity


def _check_input4_disbursements(
    input4_disbursements: data.Input4Disbursements,
    *,
    schema: TensorSchema | None = None,
) -> data.Input4Disbursements:
    """Validate `input4_disbursements` before the model reads it."""
    _active_schema = data.INPUT4_DISBURSEMENTS.schema if schema is None else schema
    _active_schema.validate(input4_disbursements)
    input4_disbursements = coerce_input_measure(
        input4_disbursements,
        dtype="float",
        series_id="input4_disbursements",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input4_disbursements[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="input4_disbursements" + repr(coordinate))
    return input4_disbursements


def _check_input4_instrument_names(
    input4_instrument_names: data.Input4InstrumentNames,
) -> data.Input4InstrumentNames:
    """Validate `input4_instrument_names` before the model reads it."""
    data.INPUT4_INSTRUMENT_NAMES.schema.validate(input4_instrument_names)
    input4_instrument_names = coerce_input_measure(
        input4_instrument_names,
        dtype="string",
        series_id="input4_instrument_names",
    )
    for coordinate in data.INPUT4_INSTRUMENT_NAMES.required:
        require_input_domain(input4_instrument_names[coordinate], {"enum": frozenset({"IDA - 50Y loans", "IDA - SML", "IDA - blend", "IDA - regular", "IDA - small economy", "IDA NEW 40-year credits", "IDA NEW 60-year credits", "IDA NEW Blend (also enter) -->", "IDA NEW Regular"})}, series_id="input4_instrument_names" + repr(coordinate))
    return input4_instrument_names


def _check_input4_blend_variant(input4_blend_variant: str) -> str:
    """Validate `input4_blend_variant` before the model reads it."""
    input4_blend_variant = coerce_input_measure(
        input4_blend_variant,
        dtype="string",
        series_id="input4_blend_variant",
    )
    require_input_domain(input4_blend_variant, {"enum": frozenset({"IDA NEW Blend fixed", "IDA NEW Blend floating"})}, series_id="input4_blend_variant")
    return input4_blend_variant


def _check_input4_blend_scale_key(
    input4_blend_scale_key: data.Input4BlendScaleKey,
) -> data.Input4BlendScaleKey:
    """Validate `input4_blend_scale_key` before the model reads it."""
    data.INPUT4_BLEND_SCALE_KEY.schema.validate(input4_blend_scale_key)
    input4_blend_scale_key = coerce_input_measure(
        input4_blend_scale_key,
        dtype="string",
        series_id="input4_blend_scale_key",
    )
    for coordinate in data.INPUT4_BLEND_SCALE_KEY.required:
        require_input_domain(input4_blend_scale_key[coordinate], {"enum": frozenset({"IDA - 50Y loans", "IDA - SML", "IDA - blend", "IDA - regular", "IDA - small economy", "IDA NEW 40-year credits", "IDA NEW 60-year credits", "IDA NEW Blend (also enter) -->", "IDA NEW Regular"})}, series_id="input4_blend_scale_key" + repr(coordinate))
    return input4_blend_scale_key


def _check_input5_grace_period(
    input5_grace_period: data.Input5GracePeriod,
) -> data.Input5GracePeriod:
    """Validate `input5_grace_period` before the model reads it."""
    data.INPUT5_GRACE_PERIOD.schema.validate(input5_grace_period)
    input5_grace_period = coerce_input_measure(
        input5_grace_period,
        dtype="int",
        series_id="input5_grace_period",
    )
    for coordinate in data.INPUT5_GRACE_PERIOD.required:
        require_input_domain(input5_grace_period[coordinate], {"between": {"min": 0, "max": 50}}, series_id="input5_grace_period" + repr(coordinate))
    return input5_grace_period


def _check_input5_interest_rate_on_domestic_debt(
    input5_interest_rate_on_domestic_debt: data.Input5InterestRateOnDomesticDebt,
    *,
    schema: TensorSchema | None = None,
) -> data.Input5InterestRateOnDomesticDebt:
    """Validate `input5_interest_rate_on_domestic_debt` before the model reads it."""
    _active_schema = data.INPUT5_INTEREST_RATE_ON_DOMESTIC_DEBT.schema if schema is None else schema
    _active_schema.validate(input5_interest_rate_on_domestic_debt)
    input5_interest_rate_on_domestic_debt = coerce_input_measure(
        input5_interest_rate_on_domestic_debt,
        dtype="float",
        series_id="input5_interest_rate_on_domestic_debt",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input5_interest_rate_on_domestic_debt[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="input5_interest_rate_on_domestic_debt" + repr(coordinate))
    return input5_interest_rate_on_domestic_debt


def _check_input5_interest_rate_on_domestic_debt_fx_long(
    input5_interest_rate_on_domestic_debt_fx_long: data.Input5InterestRateOnDomesticDebtFxLong,
    *,
    schema: TensorSchema | None = None,
) -> data.Input5InterestRateOnDomesticDebtFxLong:
    """Validate `input5_interest_rate_on_domestic_debt_fx_long` before the model reads it."""
    _active_schema = data.INPUT5_INTEREST_RATE_ON_DOMESTIC_DEBT_FX_LONG.schema if schema is None else schema
    _active_schema.validate(input5_interest_rate_on_domestic_debt_fx_long)
    input5_interest_rate_on_domestic_debt_fx_long = coerce_input_measure(
        input5_interest_rate_on_domestic_debt_fx_long,
        dtype="float",
        series_id="input5_interest_rate_on_domestic_debt_fx_long",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input5_interest_rate_on_domestic_debt_fx_long[coordinate], {"real_between": {"min": 0, "max": 1}}, series_id="input5_interest_rate_on_domestic_debt_fx_long" + repr(coordinate))
    return input5_interest_rate_on_domestic_debt_fx_long


def _check_input5_maturity(input5_maturity: data.Input5Maturity) -> data.Input5Maturity:
    """Validate `input5_maturity` before the model reads it."""
    data.INPUT5_MATURITY.schema.validate(input5_maturity)
    input5_maturity = coerce_input_measure(
        input5_maturity,
        dtype="int",
        series_id="input5_maturity",
    )
    for coordinate in data.INPUT5_MATURITY.required:
        require_input_domain(input5_maturity[coordinate], {"between": {"min": 1, "max": 100}}, series_id="input5_maturity" + repr(coordinate))
    return input5_maturity


def _check_input5_maturity_central_bank(input5_maturity_central_bank: int | str) -> int | str:
    """Validate `input5_maturity_central_bank` before the model reads it."""
    input5_maturity_central_bank = coerce_input_measure(
        input5_maturity_central_bank,
        dtype="int",
        series_id="input5_maturity_central_bank",
    )
    require_input_domain(input5_maturity_central_bank, {"between": {"min": 1, "max": 5}}, series_id="input5_maturity_central_bank")
    return input5_maturity_central_bank


def _check_input5_public_gfns_other_adjustment(
    input5_public_gfns_other_adjustment: data.Input5PublicGfnsOtherAdjustment,
    *,
    schema: TensorSchema | None = None,
) -> data.Input5PublicGfnsOtherAdjustment:
    """Validate `input5_public_gfns_other_adjustment` before the model reads it."""
    _active_schema = data.INPUT5_PUBLIC_GFNS_OTHER_ADJUSTMENT.schema if schema is None else schema
    _active_schema.validate(input5_public_gfns_other_adjustment)
    input5_public_gfns_other_adjustment = coerce_input_measure(
        input5_public_gfns_other_adjustment,
        dtype="float",
        series_id="input5_public_gfns_other_adjustment",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input5_public_gfns_other_adjustment[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input5_public_gfns_other_adjustment" + repr(coordinate))
    return input5_public_gfns_other_adjustment


def _check_input5_domestic_financing_source(
    input5_domestic_financing_source: int | str,
) -> int | str:
    """Validate `input5_domestic_financing_source` before the model reads it."""
    input5_domestic_financing_source = coerce_input_measure(
        input5_domestic_financing_source,
        dtype="int",
        series_id="input5_domestic_financing_source",
    )
    require_input_domain(input5_domestic_financing_source, {"enum": frozenset({0, 1})}, series_id="input5_domestic_financing_source")
    return input5_domestic_financing_source


def _check_input5_gfn_share(
    input5_gfn_share: data.Input5GfnShare,
    *,
    schema: TensorSchema | None = None,
) -> data.Input5GfnShare:
    """Validate `input5_gfn_share` before the model reads it."""
    _active_schema = data.INPUT5_GFN_SHARE.schema if schema is None else schema
    _active_schema.validate(input5_gfn_share)
    input5_gfn_share = coerce_input_measure(
        input5_gfn_share,
        dtype="float",
        series_id="input5_gfn_share",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input5_gfn_share[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="input5_gfn_share" + repr(coordinate))
    return input5_gfn_share


def _check_start_working_language(start_working_language: str) -> str:
    """Validate `start_working_language` before the model reads it."""
    start_working_language = coerce_input_measure(
        start_working_language,
        dtype="string",
        series_id="start_working_language",
    )
    require_input_domain(start_working_language, {"enum": frozenset({"English", "Espa\u00f1ol", "Fran\u00e7ais", "Portugues"})}, series_id="start_working_language")
    return start_working_language


def _check_country(country: str) -> str:
    """Validate `country` before the model reads it."""
    country = coerce_input_measure(country, dtype="string", series_id="country")
    require_input_domain(country, {"enum": frozenset({"Cote d'Ivoire", "Afghanistan", "Bangladesh", "Benin", "Bhutan", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Central African Republic", "Chad", "Comoros", "Congo, DR", "Congo, Republic of", "Djibouti", "Dominica", "Eritrea", "Ethiopia", "Gambia, The", "Ghana", "Grenada", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Kenya", "Kiribati", "Kyrgyz Republic", "Lao PDR", "Lesotho", "Liberia", "Madagascar", "Malawi", "Maldives", "Mali", "Marshall Islands", "Mauritania", "Micronesia", "Moldova", "Mozambique", "Myanmar", "Nepal", "Nicaragua", "Niger", "Papua New Guinea", "Rwanda", "Samoa", "Sao Tome & Principe", "Senegal", "Sierra Leone", "Solomon Islands", "Somalia", "South Sudan", "St. Lucia", "St. Vincent & the Grenadines", "Sudan", "Tajikistan", "Tanzania", "Timor-Leste", "Togo", "Tonga", "Tuvalu", "Uganda", "Uzbekistan", "Vanuatu", "Yemen, Republic of", "Zambia", "Zimbabwe"})}, series_id="country")
    return country


def _check_first_projection_year(first_projection_year: int | str) -> int | str:
    """Validate `first_projection_year` before the model reads it."""
    first_projection_year = coerce_input_measure(
        first_projection_year,
        dtype="int",
        series_id="first_projection_year",
    )
    require_input_domain(first_projection_year, {"between": {"min": 1990, "max": 2100}}, series_id="first_projection_year")
    return first_projection_year


def _check_discount_rate(discount_rate: float | str) -> float | str:
    """Validate `discount_rate` before the model reads it."""
    discount_rate = coerce_input_measure(discount_rate, dtype="float", series_id="discount_rate")
    require_input_domain(discount_rate, {"real_between": {"min": 0, "max": 1}}, series_id="discount_rate")
    return discount_rate


def _check_external_domestic_debt_definition(external_domestic_debt_definition: str) -> str:
    """Validate `external_domestic_debt_definition` before the model reads it."""
    external_domestic_debt_definition = coerce_input_measure(
        external_domestic_debt_definition,
        dtype="string",
        series_id="external_domestic_debt_definition",
    )
    require_input_domain(external_domestic_debt_definition, {"enum": frozenset({"Currency-based", "Residency-based"})}, series_id="external_domestic_debt_definition")
    return external_domestic_debt_definition


def _check_fiscal_space_moderate_assessment_flag(
    fiscal_space_moderate_assessment_flag: int | str,
) -> int | str:
    """Validate `fiscal_space_moderate_assessment_flag` before the model reads it."""
    fiscal_space_moderate_assessment_flag = coerce_input_measure(
        fiscal_space_moderate_assessment_flag,
        dtype="int",
        series_id="fiscal_space_moderate_assessment_flag",
    )
    require_input_domain(fiscal_space_moderate_assessment_flag, {"between": {"min": 0, "max": 1}}, series_id="fiscal_space_moderate_assessment_flag")
    return fiscal_space_moderate_assessment_flag


def _check_fiscal_space_stock_band(
    fiscal_space_stock_band: data.FiscalSpaceStockBand,
) -> data.FiscalSpaceStockBand:
    """Validate `fiscal_space_stock_band` before the model reads it."""
    data.FISCAL_SPACE_STOCK_BAND.schema.validate(fiscal_space_stock_band)
    fiscal_space_stock_band = coerce_input_measure(
        fiscal_space_stock_band,
        dtype="float",
        series_id="fiscal_space_stock_band",
    )
    for coordinate in data.FISCAL_SPACE_STOCK_BAND.required:
        require_input_domain(fiscal_space_stock_band[coordinate], {"real_between": {"min": 0, "max": 100}}, series_id="fiscal_space_stock_band" + repr(coordinate))
    return fiscal_space_stock_band


def _check_fiscal_space_flow_band(
    fiscal_space_flow_band: data.FiscalSpaceFlowBand,
) -> data.FiscalSpaceFlowBand:
    """Validate `fiscal_space_flow_band` before the model reads it."""
    data.FISCAL_SPACE_FLOW_BAND.schema.validate(fiscal_space_flow_band)
    fiscal_space_flow_band = coerce_input_measure(
        fiscal_space_flow_band,
        dtype="float",
        series_id="fiscal_space_flow_band",
    )
    for coordinate in data.FISCAL_SPACE_FLOW_BAND.required:
        require_input_domain(fiscal_space_flow_band[coordinate], {"real_between": {"min": 0, "max": 100}}, series_id="fiscal_space_flow_band" + repr(coordinate))
    return fiscal_space_flow_band


def _check_contingent_liability_other_elements_pct_gdp(
    contingent_liability_other_elements_pct_gdp: float | str,
) -> float | str:
    """Validate `contingent_liability_other_elements_pct_gdp` before the model reads it."""
    contingent_liability_other_elements_pct_gdp = coerce_input_measure(
        contingent_liability_other_elements_pct_gdp,
        dtype="float",
        series_id="contingent_liability_other_elements_pct_gdp",
    )
    require_input_domain(contingent_liability_other_elements_pct_gdp, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="contingent_liability_other_elements_pct_gdp")
    return contingent_liability_other_elements_pct_gdp


def _check_contingent_liability_soe_debt_pct_gdp(
    contingent_liability_soe_debt_pct_gdp: float | str,
) -> float | str:
    """Validate `contingent_liability_soe_debt_pct_gdp` before the model reads it."""
    contingent_liability_soe_debt_pct_gdp = coerce_input_measure(
        contingent_liability_soe_debt_pct_gdp,
        dtype="float",
        series_id="contingent_liability_soe_debt_pct_gdp",
    )
    require_input_domain(contingent_liability_soe_debt_pct_gdp, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="contingent_liability_soe_debt_pct_gdp")
    return contingent_liability_soe_debt_pct_gdp


def _check_contingent_liability_financial_market_pct_gdp(
    contingent_liability_financial_market_pct_gdp: float | str,
) -> float | str:
    """Validate `contingent_liability_financial_market_pct_gdp` before the model reads it."""
    contingent_liability_financial_market_pct_gdp = coerce_input_measure(
        contingent_liability_financial_market_pct_gdp,
        dtype="float",
        series_id="contingent_liability_financial_market_pct_gdp",
    )
    require_input_domain(contingent_liability_financial_market_pct_gdp, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="contingent_liability_financial_market_pct_gdp")
    return contingent_liability_financial_market_pct_gdp


def _check_ppp_capital_stock_shock_pct(ppp_capital_stock_shock_pct: float | str) -> float | str:
    """Validate `ppp_capital_stock_shock_pct` before the model reads it."""
    ppp_capital_stock_shock_pct = coerce_input_measure(
        ppp_capital_stock_shock_pct,
        dtype="float",
        series_id="ppp_capital_stock_shock_pct",
    )
    require_input_domain(ppp_capital_stock_shock_pct, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="ppp_capital_stock_shock_pct")
    return ppp_capital_stock_shock_pct


def _check_customized_public_delta(
    customized_public_delta: data.CustomizedPublicDelta,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomizedPublicDelta:
    """Validate `customized_public_delta` before the model reads it."""
    _active_schema = data.CUSTOMIZED_PUBLIC_DELTA.schema if schema is None else schema
    _active_schema.validate(customized_public_delta)
    customized_public_delta = coerce_input_measure(
        customized_public_delta,
        dtype="float",
        series_id="customized_public_delta",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(customized_public_delta[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="customized_public_delta" + repr(coordinate))
    return customized_public_delta


def _check_blend_ida_new_floating_currency(blend_ida_new_floating_currency: str) -> str:
    """Validate `blend_ida_new_floating_currency` before the model reads it."""
    blend_ida_new_floating_currency = coerce_input_measure(
        blend_ida_new_floating_currency,
        dtype="string",
        series_id="blend_ida_new_floating_currency",
    )
    require_input_domain(blend_ida_new_floating_currency, {"enum": frozenset({"EUR", "GBP", "JPY", "USD"})}, series_id="blend_ida_new_floating_currency")
    return blend_ida_new_floating_currency


def _check_input_1_rer_overvaluation(input_1_rer_overvaluation: float | str) -> float | str:
    """Validate `input_1_rer_overvaluation` before the model reads it."""
    input_1_rer_overvaluation = coerce_input_measure(
        input_1_rer_overvaluation,
        dtype="float",
        series_id="input_1_rer_overvaluation",
    )
    require_input_domain(input_1_rer_overvaluation, {"real_between": {"min": -100, "max": 100}}, series_id="input_1_rer_overvaluation")
    return input_1_rer_overvaluation


def _check_customized_public_include_scenario(customized_public_include_scenario: str) -> str:
    """Validate `customized_public_include_scenario` before the model reads it."""
    customized_public_include_scenario = coerce_input_measure(
        customized_public_include_scenario,
        dtype="string",
        series_id="customized_public_include_scenario",
    )
    require_input_domain(customized_public_include_scenario, {"enum": frozenset({"No", "Yes"})}, series_id="customized_public_include_scenario")
    return customized_public_include_scenario


def _check_input6_commodity_group_relevant(
    input6_commodity_group_relevant: data.Input6CommodityGroupRelevant,
    *,
    schema: TensorSchema | None = None,
) -> data.Input6CommodityGroupRelevant:
    """Validate `input6_commodity_group_relevant` before the model reads it."""
    _active_schema = data.INPUT6_COMMODITY_GROUP_RELEVANT.schema if schema is None else schema
    _active_schema.validate(input6_commodity_group_relevant)
    input6_commodity_group_relevant = coerce_input_measure(
        input6_commodity_group_relevant,
        dtype="string",
        series_id="input6_commodity_group_relevant",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input6_commodity_group_relevant[coordinate], {"enum": frozenset({"No", "Yes"})}, series_id="input6_commodity_group_relevant" + repr(coordinate))
    return input6_commodity_group_relevant


def _check_input8_sdr_interest_historical(
    input8_sdr_interest_historical: data.Input8SdrInterestHistorical,
    *,
    schema: TensorSchema | None = None,
) -> data.Input8SdrInterestHistorical:
    """Validate `input8_sdr_interest_historical` before the model reads it."""
    _active_schema = data.INPUT8_SDR_INTEREST_HISTORICAL.schema if schema is None else schema
    _active_schema.validate(input8_sdr_interest_historical)
    input8_sdr_interest_historical = coerce_input_measure(
        input8_sdr_interest_historical,
        dtype="float",
        series_id="input8_sdr_interest_historical",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input8_sdr_interest_historical[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input8_sdr_interest_historical" + repr(coordinate))
    return input8_sdr_interest_historical


def _check_input8_sdr_interest(
    input8_sdr_interest: data.Input8SdrInterest,
    *,
    schema: TensorSchema | None = None,
) -> data.Input8SdrInterest:
    """Validate `input8_sdr_interest` before the model reads it."""
    _active_schema = data.INPUT8_SDR_INTEREST.schema if schema is None else schema
    _active_schema.validate(input8_sdr_interest)
    input8_sdr_interest = coerce_input_measure(
        input8_sdr_interest,
        dtype="float",
        series_id="input8_sdr_interest",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input8_sdr_interest[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="input8_sdr_interest" + repr(coordinate))
    return input8_sdr_interest


def _check_input8_sdr_interest_rate(input8_sdr_interest_rate: float | str) -> float | str:
    """Validate `input8_sdr_interest_rate` before the model reads it."""
    input8_sdr_interest_rate = coerce_input_measure(
        input8_sdr_interest_rate,
        dtype="float",
        series_id="input8_sdr_interest_rate",
    )
    require_input_domain(input8_sdr_interest_rate, {"real_between": {"min": 0, "max": 1}}, series_id="input8_sdr_interest_rate")
    return input8_sdr_interest_rate


def _check_input6_tailored_tests_enabled(input6_tailored_tests_enabled: str) -> str:
    """Validate `input6_tailored_tests_enabled` before the model reads it."""
    input6_tailored_tests_enabled = coerce_input_measure(
        input6_tailored_tests_enabled,
        dtype="string",
        series_id="input6_tailored_tests_enabled",
    )
    require_input_domain(input6_tailored_tests_enabled, {"enum": frozenset({"Off", "On"})}, series_id="input6_tailored_tests_enabled")
    return input6_tailored_tests_enabled


def _check_input6_standard_size_threshold_mode(input6_standard_size_threshold_mode: str) -> str:
    """Validate `input6_standard_size_threshold_mode` before the model reads it."""
    input6_standard_size_threshold_mode = coerce_input_measure(
        input6_standard_size_threshold_mode,
        dtype="string",
        series_id="input6_standard_size_threshold_mode",
    )
    require_input_domain(input6_standard_size_threshold_mode, {"enum": frozenset({"New", "Old"})}, series_id="input6_standard_size_threshold_mode")
    return input6_standard_size_threshold_mode


def _check_input6_standard_interactions(input6_standard_interactions: str) -> str:
    """Validate `input6_standard_interactions` before the model reads it."""
    input6_standard_interactions = coerce_input_measure(
        input6_standard_interactions,
        dtype="string",
        series_id="input6_standard_interactions",
    )
    require_input_domain(input6_standard_interactions, {"enum": frozenset({"Off", "On"})}, series_id="input6_standard_interactions")
    return input6_standard_interactions


def _check_input6_standard_user_defined_threshold(
    input6_standard_user_defined_threshold: data.Input6StandardUserDefinedThreshold,
) -> data.Input6StandardUserDefinedThreshold:
    """Validate `input6_standard_user_defined_threshold` before the model reads it."""
    data.INPUT6_STANDARD_USER_DEFINED_THRESHOLD.schema.validate(input6_standard_user_defined_threshold)
    input6_standard_user_defined_threshold = coerce_input_measure(
        input6_standard_user_defined_threshold,
        dtype="string",
        series_id="input6_standard_user_defined_threshold",
    )
    for coordinate in data.INPUT6_STANDARD_USER_DEFINED_THRESHOLD.required:
        require_input_domain(input6_standard_user_defined_threshold[coordinate], {"enum": frozenset({"Baseline projection only", "Historical average only", "Whichever is lower"})}, series_id="input6_standard_user_defined_threshold" + repr(coordinate))
    return input6_standard_user_defined_threshold


def _check_input3_input_3_macro_gross_domestic_product_us_dollars(
    input3_input_3_macro_gross_domestic_product_us_dollars: data.Input3Input3MacroGrossDomesticProductUsDollars,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroGrossDomesticProductUsDollars:
    """Validate `input3_input_3_macro_gross_domestic_product_us_dollars` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_GROSS_DOMESTIC_PRODUCT_US_DOLLARS.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_gross_domestic_product_us_dollars)
    input3_input_3_macro_gross_domestic_product_us_dollars = coerce_input_measure(
        input3_input_3_macro_gross_domestic_product_us_dollars,
        dtype="float",
        series_id="input3_input_3_macro_gross_domestic_product_us_dollars",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_gross_domestic_product_us_dollars[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_gross_domestic_product_us_dollars" + repr(coordinate))
    return input3_input_3_macro_gross_domestic_product_us_dollars


def _check_input3_input_3_macro_real_gross_domestic_product(
    input3_input_3_macro_real_gross_domestic_product: data.Input3Input3MacroRealGrossDomesticProduct,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroRealGrossDomesticProduct:
    """Validate `input3_input_3_macro_real_gross_domestic_product` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_REAL_GROSS_DOMESTIC_PRODUCT.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_real_gross_domestic_product)
    input3_input_3_macro_real_gross_domestic_product = coerce_input_measure(
        input3_input_3_macro_real_gross_domestic_product,
        dtype="float",
        series_id="input3_input_3_macro_real_gross_domestic_product",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_real_gross_domestic_product[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_real_gross_domestic_product" + repr(coordinate))
    return input3_input_3_macro_real_gross_domestic_product


def _check_input3_input_3_macro_u_s_deflator(
    input3_input_3_macro_u_s_deflator: data.Input3Input3MacroUSDeflator,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroUSDeflator:
    """Validate `input3_input_3_macro_u_s_deflator` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_U_S_DEFLATOR.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_u_s_deflator)
    input3_input_3_macro_u_s_deflator = coerce_input_measure(
        input3_input_3_macro_u_s_deflator,
        dtype="float",
        series_id="input3_input_3_macro_u_s_deflator",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_u_s_deflator[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_u_s_deflator" + repr(coordinate))
    return input3_input_3_macro_u_s_deflator


def _check_input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p(
    input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p: data.Input3Input3MacroNationalCurrencyPerUSDollarEOP,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroNationalCurrencyPerUSDollarEOP:
    """Validate `input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_NATIONAL_CURRENCY_PER_U_S_DOLLAR_E_O_P.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p)
    input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p = coerce_input_measure(
        input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p,
        dtype="float",
        series_id="input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p" + repr(coordinate))
    return input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p


def _check_input3_input_3_macro_national_currency_per_u_s_dollar_p_a(
    input3_input_3_macro_national_currency_per_u_s_dollar_p_a: data.Input3Input3MacroNationalCurrencyPerUSDollarPA,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroNationalCurrencyPerUSDollarPA:
    """Validate `input3_input_3_macro_national_currency_per_u_s_dollar_p_a` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_NATIONAL_CURRENCY_PER_U_S_DOLLAR_P_A.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_national_currency_per_u_s_dollar_p_a)
    input3_input_3_macro_national_currency_per_u_s_dollar_p_a = coerce_input_measure(
        input3_input_3_macro_national_currency_per_u_s_dollar_p_a,
        dtype="float",
        series_id="input3_input_3_macro_national_currency_per_u_s_dollar_p_a",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_national_currency_per_u_s_dollar_p_a[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_national_currency_per_u_s_dollar_p_a" + repr(coordinate))
    return input3_input_3_macro_national_currency_per_u_s_dollar_p_a


def _check_input3_input_3_macro_government_revenue_and_grants(
    input3_input_3_macro_government_revenue_and_grants: data.Input3Input3MacroGovernmentRevenueAndGrants,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroGovernmentRevenueAndGrants:
    """Validate `input3_input_3_macro_government_revenue_and_grants` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_GOVERNMENT_REVENUE_AND_GRANTS.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_government_revenue_and_grants)
    input3_input_3_macro_government_revenue_and_grants = coerce_input_measure(
        input3_input_3_macro_government_revenue_and_grants,
        dtype="float",
        series_id="input3_input_3_macro_government_revenue_and_grants",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_government_revenue_and_grants[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_government_revenue_and_grants" + repr(coordinate))
    return input3_input_3_macro_government_revenue_and_grants


def _check_input3_input_3_macro_government_grants(
    input3_input_3_macro_government_grants: data.Input3Input3MacroGovernmentGrants,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroGovernmentGrants:
    """Validate `input3_input_3_macro_government_grants` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_GOVERNMENT_GRANTS.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_government_grants)
    input3_input_3_macro_government_grants = coerce_input_measure(
        input3_input_3_macro_government_grants,
        dtype="float",
        series_id="input3_input_3_macro_government_grants",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_government_grants[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_government_grants" + repr(coordinate))
    return input3_input_3_macro_government_grants


def _check_in3_macro_government_primary_expenditures_this_used_be(
    in3_macro_government_primary_expenditures_this_used_be: data.In3MacroGovernmentPrimaryExpendituresThisUsedBe,
    *,
    schema: TensorSchema | None = None,
) -> data.In3MacroGovernmentPrimaryExpendituresThisUsedBe:
    """Validate `in3_macro_government_primary_expenditures_this_used_be` before the model reads it."""
    _active_schema = data.IN3_MACRO_GOVERNMENT_PRIMARY_EXPENDITURES_THIS_USED_BE.schema if schema is None else schema
    _active_schema.validate(in3_macro_government_primary_expenditures_this_used_be)
    in3_macro_government_primary_expenditures_this_used_be = coerce_input_measure(
        in3_macro_government_primary_expenditures_this_used_be,
        dtype="float",
        series_id="in3_macro_government_primary_expenditures_this_used_be",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(in3_macro_government_primary_expenditures_this_used_be[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="in3_macro_government_primary_expenditures_this_used_be" + repr(coordinate))
    return in3_macro_government_primary_expenditures_this_used_be


def _check_in3_macro_public_sector_liquid_assets_stock_e_g_cash(
    in3_macro_public_sector_liquid_assets_stock_e_g_cash: data.In3MacroPublicSectorLiquidAssetsStockEGCash,
    *,
    schema: TensorSchema | None = None,
) -> data.In3MacroPublicSectorLiquidAssetsStockEGCash:
    """Validate `in3_macro_public_sector_liquid_assets_stock_e_g_cash` before the model reads it."""
    _active_schema = data.IN3_MACRO_PUBLIC_SECTOR_LIQUID_ASSETS_STOCK_E_G_CASH.schema if schema is None else schema
    _active_schema.validate(in3_macro_public_sector_liquid_assets_stock_e_g_cash)
    in3_macro_public_sector_liquid_assets_stock_e_g_cash = coerce_input_measure(
        in3_macro_public_sector_liquid_assets_stock_e_g_cash,
        dtype="float",
        series_id="in3_macro_public_sector_liquid_assets_stock_e_g_cash",
        enum=frozenset({"n.a."}),
    )
    for coordinate in _active_schema.domain:
        require_input_domain(in3_macro_public_sector_liquid_assets_stock_e_g_cash[coordinate], {"enum": frozenset({"n.a."}), "real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="in3_macro_public_sector_liquid_assets_stock_e_g_cash" + repr(coordinate))
    return in3_macro_public_sector_liquid_assets_stock_e_g_cash


def _check_in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g(
    in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g: data.In3MacroLiquidFinancialAssetsUsedMeetGfnsFlowEG,
    *,
    schema: TensorSchema | None = None,
) -> data.In3MacroLiquidFinancialAssetsUsedMeetGfnsFlowEG:
    """Validate `in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g` before the model reads it."""
    _active_schema = data.IN3_MACRO_LIQUID_FINANCIAL_ASSETS_USED_MEET_GFNS_FLOW_E_G.schema if schema is None else schema
    _active_schema.validate(in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g)
    in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g = coerce_input_measure(
        in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g,
        dtype="float",
        series_id="in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g" + repr(coordinate))
    return in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g


def _check_input3_input_3_macro_privatization_proceeds(
    input3_input_3_macro_privatization_proceeds: data.Input3Input3MacroPrivatizationProceeds,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroPrivatizationProceeds:
    """Validate `input3_input_3_macro_privatization_proceeds` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_PRIVATIZATION_PROCEEDS.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_privatization_proceeds)
    input3_input_3_macro_privatization_proceeds = coerce_input_measure(
        input3_input_3_macro_privatization_proceeds,
        dtype="float",
        series_id="input3_input_3_macro_privatization_proceeds",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_privatization_proceeds[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_privatization_proceeds" + repr(coordinate))
    return input3_input_3_macro_privatization_proceeds


def _check_in3_macro_recognition_of_contingent_liab_e_g_bank(
    in3_macro_recognition_of_contingent_liab_e_g_bank: data.In3MacroRecognitionOfContingentLiabEGBank,
    *,
    schema: TensorSchema | None = None,
) -> data.In3MacroRecognitionOfContingentLiabEGBank:
    """Validate `in3_macro_recognition_of_contingent_liab_e_g_bank` before the model reads it."""
    _active_schema = data.IN3_MACRO_RECOGNITION_OF_CONTINGENT_LIAB_E_G_BANK.schema if schema is None else schema
    _active_schema.validate(in3_macro_recognition_of_contingent_liab_e_g_bank)
    in3_macro_recognition_of_contingent_liab_e_g_bank = coerce_input_measure(
        in3_macro_recognition_of_contingent_liab_e_g_bank,
        dtype="float",
        series_id="in3_macro_recognition_of_contingent_liab_e_g_bank",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(in3_macro_recognition_of_contingent_liab_e_g_bank[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="in3_macro_recognition_of_contingent_liab_e_g_bank" + repr(coordinate))
    return in3_macro_recognition_of_contingent_liab_e_g_bank


def _check_input3_input_3_macro_debt_relief_non_multilateral_hipc(
    input3_input_3_macro_debt_relief_non_multilateral_hipc: data.Input3Input3MacroDebtReliefNonMultilateralHipc,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroDebtReliefNonMultilateralHipc:
    """Validate `input3_input_3_macro_debt_relief_non_multilateral_hipc` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_DEBT_RELIEF_NON_MULTILATERAL_HIPC.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_debt_relief_non_multilateral_hipc)
    input3_input_3_macro_debt_relief_non_multilateral_hipc = coerce_input_measure(
        input3_input_3_macro_debt_relief_non_multilateral_hipc,
        dtype="float",
        series_id="input3_input_3_macro_debt_relief_non_multilateral_hipc",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_debt_relief_non_multilateral_hipc[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_debt_relief_non_multilateral_hipc" + repr(coordinate))
    return input3_input_3_macro_debt_relief_non_multilateral_hipc


def _check_input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify(
    input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify: data.Input3Input3MacroOtherDebtCreatingOrReducingFlowPleaseSpecify,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroOtherDebtCreatingOrReducingFlowPleaseSpecify:
    """Validate `input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_OTHER_DEBT_CREATING_OR_REDUCING_FLOW_PLEASE_SPECIFY.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify)
    input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify = coerce_input_measure(
        input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify,
        dtype="float",
        series_id="input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify" + repr(coordinate))
    return input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify


def _check_input3_input_3_macro_current_account(
    input3_input_3_macro_current_account: data.Input3Input3MacroCurrentAccount,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroCurrentAccount:
    """Validate `input3_input_3_macro_current_account` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_CURRENT_ACCOUNT.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_current_account)
    input3_input_3_macro_current_account = coerce_input_measure(
        input3_input_3_macro_current_account,
        dtype="float",
        series_id="input3_input_3_macro_current_account",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_current_account[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_current_account" + repr(coordinate))
    return input3_input_3_macro_current_account


def _check_input3_input_3_macro_exports_of_goods_and_services(
    input3_input_3_macro_exports_of_goods_and_services: data.Input3Input3MacroExportsOfGoodsAndServices,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroExportsOfGoodsAndServices:
    """Validate `input3_input_3_macro_exports_of_goods_and_services` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_EXPORTS_OF_GOODS_AND_SERVICES.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_exports_of_goods_and_services)
    input3_input_3_macro_exports_of_goods_and_services = coerce_input_measure(
        input3_input_3_macro_exports_of_goods_and_services,
        dtype="float",
        series_id="input3_input_3_macro_exports_of_goods_and_services",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_exports_of_goods_and_services[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_exports_of_goods_and_services" + repr(coordinate))
    return input3_input_3_macro_exports_of_goods_and_services


def _check_input3_input_3_macro_exports_commodity_fuel(
    input3_input_3_macro_exports_commodity_fuel: data.Input3Input3MacroExportsCommodityFuel,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroExportsCommodityFuel:
    """Validate `input3_input_3_macro_exports_commodity_fuel` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_EXPORTS_COMMODITY_FUEL.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_exports_commodity_fuel)
    input3_input_3_macro_exports_commodity_fuel = coerce_input_measure(
        input3_input_3_macro_exports_commodity_fuel,
        dtype="float",
        series_id="input3_input_3_macro_exports_commodity_fuel",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_exports_commodity_fuel[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_exports_commodity_fuel" + repr(coordinate))
    return input3_input_3_macro_exports_commodity_fuel


def _check_input3_input_3_macro_exports_commodity_non_fuel(
    input3_input_3_macro_exports_commodity_non_fuel: data.Input3Input3MacroExportsCommodityNonFuel,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroExportsCommodityNonFuel:
    """Validate `input3_input_3_macro_exports_commodity_non_fuel` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_EXPORTS_COMMODITY_NON_FUEL.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_exports_commodity_non_fuel)
    input3_input_3_macro_exports_commodity_non_fuel = coerce_input_measure(
        input3_input_3_macro_exports_commodity_non_fuel,
        dtype="float",
        series_id="input3_input_3_macro_exports_commodity_non_fuel",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_exports_commodity_non_fuel[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_exports_commodity_non_fuel" + repr(coordinate))
    return input3_input_3_macro_exports_commodity_non_fuel


def _check_input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number(
    input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number: data.Input3Input3MacroImportsOfGoodsAndServicesEnterAsAPositiveNumber,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroImportsOfGoodsAndServicesEnterAsAPositiveNumber:
    """Validate `input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_IMPORTS_OF_GOODS_AND_SERVICES_ENTER_AS_A_POSITIVE_NUMBER.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number)
    input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number = coerce_input_measure(
        input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number,
        dtype="float",
        series_id="input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number" + repr(coordinate))
    return input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number


def _check_input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number(
    input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number: data.Input3Input3MacroImportsCommodityFuelEnterAsAPositiveNumber,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroImportsCommodityFuelEnterAsAPositiveNumber:
    """Validate `input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_IMPORTS_COMMODITY_FUEL_ENTER_AS_A_POSITIVE_NUMBER.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number)
    input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number = coerce_input_measure(
        input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number,
        dtype="float",
        series_id="input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number" + repr(coordinate))
    return input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number


def _check_input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number(
    input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number: data.Input3Input3MacroImportsCommodityNonFuelEnterAsAPositiveNumber,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroImportsCommodityNonFuelEnterAsAPositiveNumber:
    """Validate `input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_IMPORTS_COMMODITY_NON_FUEL_ENTER_AS_A_POSITIVE_NUMBER.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number)
    input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number = coerce_input_measure(
        input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number,
        dtype="float",
        series_id="input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number" + repr(coordinate))
    return input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number


def _check_input3_input_3_macro_current_transfers_net(
    input3_input_3_macro_current_transfers_net: data.Input3Input3MacroCurrentTransfersNet,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroCurrentTransfersNet:
    """Validate `input3_input_3_macro_current_transfers_net` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_CURRENT_TRANSFERS_NET.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_current_transfers_net)
    input3_input_3_macro_current_transfers_net = coerce_input_measure(
        input3_input_3_macro_current_transfers_net,
        dtype="float",
        series_id="input3_input_3_macro_current_transfers_net",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_current_transfers_net[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_current_transfers_net" + repr(coordinate))
    return input3_input_3_macro_current_transfers_net


def _check_input3_input_3_macro_foreign_direct_investment(
    input3_input_3_macro_foreign_direct_investment: data.Input3Input3MacroForeignDirectInvestment,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3MacroForeignDirectInvestment:
    """Validate `input3_input_3_macro_foreign_direct_investment` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_MACRO_FOREIGN_DIRECT_INVESTMENT.schema if schema is None else schema
    _active_schema.validate(input3_input_3_macro_foreign_direct_investment)
    input3_input_3_macro_foreign_direct_investment = coerce_input_measure(
        input3_input_3_macro_foreign_direct_investment,
        dtype="float",
        series_id="input3_input_3_macro_foreign_direct_investment",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_macro_foreign_direct_investment[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_macro_foreign_direct_investment" + repr(coordinate))
    return input3_input_3_macro_foreign_direct_investment


def _check_input3_input_3_external_debt_ppg_mlt_external_debt_outstanding(
    input3_input_3_external_debt_ppg_mlt_external_debt_outstanding: data.Input3Input3ExternalDebtPpgMltExternalDebtOutstanding,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPpgMltExternalDebtOutstanding:
    """Validate `input3_input_3_external_debt_ppg_mlt_external_debt_outstanding` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PPG_MLT_EXTERNAL_DEBT_OUTSTANDING.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_ppg_mlt_external_debt_outstanding)
    input3_input_3_external_debt_ppg_mlt_external_debt_outstanding = coerce_input_measure(
        input3_input_3_external_debt_ppg_mlt_external_debt_outstanding,
        dtype="float",
        series_id="input3_input_3_external_debt_ppg_mlt_external_debt_outstanding",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_ppg_mlt_external_debt_outstanding[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_ppg_mlt_external_debt_outstanding" + repr(coordinate))
    return input3_input_3_external_debt_ppg_mlt_external_debt_outstanding


def _check_input3_input_3_external_debt_ppg_st_external_debt_outstanding(
    input3_input_3_external_debt_ppg_st_external_debt_outstanding: data.Input3Input3ExternalDebtPpgStExternalDebtOutstanding,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPpgStExternalDebtOutstanding:
    """Validate `input3_input_3_external_debt_ppg_st_external_debt_outstanding` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PPG_ST_EXTERNAL_DEBT_OUTSTANDING.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_ppg_st_external_debt_outstanding)
    input3_input_3_external_debt_ppg_st_external_debt_outstanding = coerce_input_measure(
        input3_input_3_external_debt_ppg_st_external_debt_outstanding,
        dtype="float",
        series_id="input3_input_3_external_debt_ppg_st_external_debt_outstanding",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_ppg_st_external_debt_outstanding[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_ppg_st_external_debt_outstanding" + repr(coordinate))
    return input3_input_3_external_debt_ppg_st_external_debt_outstanding


def _check_input3_input_3_external_debt_ppg_external_debt_interest_due(
    input3_input_3_external_debt_ppg_external_debt_interest_due: data.Input3Input3ExternalDebtPpgExternalDebtInterestDue,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPpgExternalDebtInterestDue:
    """Validate `input3_input_3_external_debt_ppg_external_debt_interest_due` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PPG_EXTERNAL_DEBT_INTEREST_DUE.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_ppg_external_debt_interest_due)
    input3_input_3_external_debt_ppg_external_debt_interest_due = coerce_input_measure(
        input3_input_3_external_debt_ppg_external_debt_interest_due,
        dtype="float",
        series_id="input3_input_3_external_debt_ppg_external_debt_interest_due",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_ppg_external_debt_interest_due[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_ppg_external_debt_interest_due" + repr(coordinate))
    return input3_input_3_external_debt_ppg_external_debt_interest_due


def _check_input3_input_3_external_debt_ppg_external_arrears(
    input3_input_3_external_debt_ppg_external_arrears: data.Input3Input3ExternalDebtPpgExternalArrears,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPpgExternalArrears:
    """Validate `input3_input_3_external_debt_ppg_external_arrears` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PPG_EXTERNAL_ARREARS.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_ppg_external_arrears)
    input3_input_3_external_debt_ppg_external_arrears = coerce_input_measure(
        input3_input_3_external_debt_ppg_external_arrears,
        dtype="float",
        series_id="input3_input_3_external_debt_ppg_external_arrears",
        enum=frozenset({"n.a."}),
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_ppg_external_arrears[coordinate], {"enum": frozenset({"n.a."}), "real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_ppg_external_arrears" + repr(coordinate))
    return input3_input_3_external_debt_ppg_external_arrears


def _check_input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding(
    input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding: data.Input3Input3ExternalDebtPrivateSectorMltExternalDebtOutstanding,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPrivateSectorMltExternalDebtOutstanding:
    """Validate `input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PRIVATE_SECTOR_MLT_EXTERNAL_DEBT_OUTSTANDING.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding)
    input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding = coerce_input_measure(
        input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding,
        dtype="float",
        series_id="input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding" + repr(coordinate))
    return input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding


def _check_input3_input_3_external_debt_private_sector_st_external_debt_outstanding(
    input3_input_3_external_debt_private_sector_st_external_debt_outstanding: data.Input3Input3ExternalDebtPrivateSectorStExternalDebtOutstanding,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPrivateSectorStExternalDebtOutstanding:
    """Validate `input3_input_3_external_debt_private_sector_st_external_debt_outstanding` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PRIVATE_SECTOR_ST_EXTERNAL_DEBT_OUTSTANDING.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_private_sector_st_external_debt_outstanding)
    input3_input_3_external_debt_private_sector_st_external_debt_outstanding = coerce_input_measure(
        input3_input_3_external_debt_private_sector_st_external_debt_outstanding,
        dtype="float",
        series_id="input3_input_3_external_debt_private_sector_st_external_debt_outstanding",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_private_sector_st_external_debt_outstanding[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_private_sector_st_external_debt_outstanding" + repr(coordinate))
    return input3_input_3_external_debt_private_sector_st_external_debt_outstanding


def _check_input3_input_3_external_debt_private_external_debt_interest_due(
    input3_input_3_external_debt_private_external_debt_interest_due: data.Input3Input3ExternalDebtPrivateExternalDebtInterestDue,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPrivateExternalDebtInterestDue:
    """Validate `input3_input_3_external_debt_private_external_debt_interest_due` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PRIVATE_EXTERNAL_DEBT_INTEREST_DUE.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_private_external_debt_interest_due)
    input3_input_3_external_debt_private_external_debt_interest_due = coerce_input_measure(
        input3_input_3_external_debt_private_external_debt_interest_due,
        dtype="float",
        series_id="input3_input_3_external_debt_private_external_debt_interest_due",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_private_external_debt_interest_due[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_private_external_debt_interest_due" + repr(coordinate))
    return input3_input_3_external_debt_private_external_debt_interest_due


def _check_input3_input_3_external_debt_private_mlt_external_debt_amortization_due(
    input3_input_3_external_debt_private_mlt_external_debt_amortization_due: data.Input3Input3ExternalDebtPrivateMltExternalDebtAmortizationDue,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3ExternalDebtPrivateMltExternalDebtAmortizationDue:
    """Validate `input3_input_3_external_debt_private_mlt_external_debt_amortization_due` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_EXTERNAL_DEBT_PRIVATE_MLT_EXTERNAL_DEBT_AMORTIZATION_DUE.schema if schema is None else schema
    _active_schema.validate(input3_input_3_external_debt_private_mlt_external_debt_amortization_due)
    input3_input_3_external_debt_private_mlt_external_debt_amortization_due = coerce_input_measure(
        input3_input_3_external_debt_private_mlt_external_debt_amortization_due,
        dtype="float",
        series_id="input3_input_3_external_debt_private_mlt_external_debt_amortization_due",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_external_debt_private_mlt_external_debt_amortization_due[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_external_debt_private_mlt_external_debt_amortization_due" + repr(coordinate))
    return input3_input_3_external_debt_private_mlt_external_debt_amortization_due


def _check_input3_input_3_old_debt_service_total_principal_payment(
    input3_input_3_old_debt_service_total_principal_payment: data.Input3Input3OldDebtServiceTotalPrincipalPayment,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3Input3OldDebtServiceTotalPrincipalPayment:
    """Validate `input3_input_3_old_debt_service_total_principal_payment` before the model reads it."""
    _active_schema = data.INPUT3_INPUT_3_OLD_DEBT_SERVICE_TOTAL_PRINCIPAL_PAYMENT.schema if schema is None else schema
    _active_schema.validate(input3_input_3_old_debt_service_total_principal_payment)
    input3_input_3_old_debt_service_total_principal_payment = coerce_input_measure(
        input3_input_3_old_debt_service_total_principal_payment,
        dtype="float",
        series_id="input3_input_3_old_debt_service_total_principal_payment",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_input_3_old_debt_service_total_principal_payment[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_input_3_old_debt_service_total_principal_payment" + repr(coordinate))
    return input3_input_3_old_debt_service_total_principal_payment


def _check_customized_public_template_anchor(
    customized_public_template_anchor: float | str,
) -> float | str:
    """Validate `customized_public_template_anchor` before the model reads it."""
    customized_public_template_anchor = coerce_input_measure(
        customized_public_template_anchor,
        dtype="float",
        series_id="customized_public_template_anchor",
    )
    require_input_domain(customized_public_template_anchor, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_template_anchor")
    return customized_public_template_anchor


def _check_customized_public_natural_disaster_year(
    customized_public_natural_disaster_year: int | str,
) -> int | str:
    """Validate `customized_public_natural_disaster_year` before the model reads it."""
    customized_public_natural_disaster_year = coerce_input_measure(
        customized_public_natural_disaster_year,
        dtype="int",
        series_id="customized_public_natural_disaster_year",
    )
    require_input_domain(customized_public_natural_disaster_year, {"between": {"min": 0, "max": 50}}, series_id="customized_public_natural_disaster_year")
    return customized_public_natural_disaster_year


def _check_customized_public_external_mlt_disbursement_profile(
    customized_public_external_mlt_disbursement_profile: float | str,
) -> float | str:
    """Validate `customized_public_external_mlt_disbursement_profile` before the model reads it."""
    customized_public_external_mlt_disbursement_profile = coerce_input_measure(
        customized_public_external_mlt_disbursement_profile,
        dtype="float",
        series_id="customized_public_external_mlt_disbursement_profile",
    )
    require_input_domain(customized_public_external_mlt_disbursement_profile, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_external_mlt_disbursement_profile")
    return customized_public_external_mlt_disbursement_profile


def _check_customized_public_new_forex_borrowing_cumulative_overflow(
    customized_public_new_forex_borrowing_cumulative_overflow: data.CustomizedPublicNewForexBorrowingCumulativeOverflow,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomizedPublicNewForexBorrowingCumulativeOverflow:
    """Validate `customized_public_new_forex_borrowing_cumulative_overflow` before the model reads it."""
    _active_schema = data.CUSTOMIZED_PUBLIC_NEW_FOREX_BORROWING_CUMULATIVE_OVERFLOW.schema if schema is None else schema
    _active_schema.validate(customized_public_new_forex_borrowing_cumulative_overflow)
    customized_public_new_forex_borrowing_cumulative_overflow = coerce_input_measure(
        customized_public_new_forex_borrowing_cumulative_overflow,
        dtype="float",
        series_id="customized_public_new_forex_borrowing_cumulative_overflow",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(customized_public_new_forex_borrowing_cumulative_overflow[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_new_forex_borrowing_cumulative_overflow" + repr(coordinate))
    return customized_public_new_forex_borrowing_cumulative_overflow


def _check_customized_public_new_domestic_mlt_cumulative_overflow(
    customized_public_new_domestic_mlt_cumulative_overflow: data.CustomizedPublicNewDomesticMltCumulativeOverflow,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomizedPublicNewDomesticMltCumulativeOverflow:
    """Validate `customized_public_new_domestic_mlt_cumulative_overflow` before the model reads it."""
    _active_schema = data.CUSTOMIZED_PUBLIC_NEW_DOMESTIC_MLT_CUMULATIVE_OVERFLOW.schema if schema is None else schema
    _active_schema.validate(customized_public_new_domestic_mlt_cumulative_overflow)
    customized_public_new_domestic_mlt_cumulative_overflow = coerce_input_measure(
        customized_public_new_domestic_mlt_cumulative_overflow,
        dtype="float",
        series_id="customized_public_new_domestic_mlt_cumulative_overflow",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(customized_public_new_domestic_mlt_cumulative_overflow[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_new_domestic_mlt_cumulative_overflow" + repr(coordinate))
    return customized_public_new_domestic_mlt_cumulative_overflow


def _check_customized_public_residual_overflow(
    customized_public_residual_overflow: data.CustomizedPublicResidualOverflow,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomizedPublicResidualOverflow:
    """Validate `customized_public_residual_overflow` before the model reads it."""
    _active_schema = data.CUSTOMIZED_PUBLIC_RESIDUAL_OVERFLOW.schema if schema is None else schema
    _active_schema.validate(customized_public_residual_overflow)
    customized_public_residual_overflow = coerce_input_measure(
        customized_public_residual_overflow,
        dtype="float",
        series_id="customized_public_residual_overflow",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(customized_public_residual_overflow[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_residual_overflow" + repr(coordinate))
    return customized_public_residual_overflow


def _check_customized_public_new_forex_debt_stock_initial(
    customized_public_new_forex_debt_stock_initial: float | str | None,
) -> float | str | None:
    """Validate `customized_public_new_forex_debt_stock_initial` before the model reads it."""
    customized_public_new_forex_debt_stock_initial = coerce_input_measure(
        customized_public_new_forex_debt_stock_initial,
        dtype="float",
        series_id="customized_public_new_forex_debt_stock_initial",
    )
    require_input_domain(customized_public_new_forex_debt_stock_initial, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_new_forex_debt_stock_initial")
    return customized_public_new_forex_debt_stock_initial


def _check_customized_public_domestic_mlt_interest_initial(
    customized_public_domestic_mlt_interest_initial: float | str,
) -> float | str:
    """Validate `customized_public_domestic_mlt_interest_initial` before the model reads it."""
    customized_public_domestic_mlt_interest_initial = coerce_input_measure(
        customized_public_domestic_mlt_interest_initial,
        dtype="float",
        series_id="customized_public_domestic_mlt_interest_initial",
    )
    require_input_domain(customized_public_domestic_mlt_interest_initial, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_domestic_mlt_interest_initial")
    return customized_public_domestic_mlt_interest_initial


def _check_customized_public_domestic_st_interest_initial(
    customized_public_domestic_st_interest_initial: float | str | None,
) -> float | str | None:
    """Validate `customized_public_domestic_st_interest_initial` before the model reads it."""
    customized_public_domestic_st_interest_initial = coerce_input_measure(
        customized_public_domestic_st_interest_initial,
        dtype="float",
        series_id="customized_public_domestic_st_interest_initial",
    )
    require_input_domain(customized_public_domestic_st_interest_initial, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_public_domestic_st_interest_initial")
    return customized_public_domestic_st_interest_initial


def _check_customized_external_debt_profile_period(
    customized_external_debt_profile_period: int | str,
) -> int | str:
    """Validate `customized_external_debt_profile_period` before the model reads it."""
    customized_external_debt_profile_period = coerce_input_measure(
        customized_external_debt_profile_period,
        dtype="int",
        series_id="customized_external_debt_profile_period",
    )
    require_input_domain(customized_external_debt_profile_period, {"between": {"min": 0, "max": 50}}, series_id="customized_external_debt_profile_period")
    return customized_external_debt_profile_period


def _check_customized_external_debt_profile_disbursement(
    customized_external_debt_profile_disbursement: float | str,
) -> float | str:
    """Validate `customized_external_debt_profile_disbursement` before the model reads it."""
    customized_external_debt_profile_disbursement = coerce_input_measure(
        customized_external_debt_profile_disbursement,
        dtype="float",
        series_id="customized_external_debt_profile_disbursement",
    )
    require_input_domain(customized_external_debt_profile_disbursement, {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_external_debt_profile_disbursement")
    return customized_external_debt_profile_disbursement


def _check_customized_external_new_forex_borrowing_cumulative_overflow(
    customized_external_new_forex_borrowing_cumulative_overflow: data.CustomizedExternalNewForexBorrowingCumulativeOverflow,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomizedExternalNewForexBorrowingCumulativeOverflow:
    """Validate `customized_external_new_forex_borrowing_cumulative_overflow` before the model reads it."""
    _active_schema = data.CUSTOMIZED_EXTERNAL_NEW_FOREX_BORROWING_CUMULATIVE_OVERFLOW.schema if schema is None else schema
    _active_schema.validate(customized_external_new_forex_borrowing_cumulative_overflow)
    customized_external_new_forex_borrowing_cumulative_overflow = coerce_input_measure(
        customized_external_new_forex_borrowing_cumulative_overflow,
        dtype="float",
        series_id="customized_external_new_forex_borrowing_cumulative_overflow",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(customized_external_new_forex_borrowing_cumulative_overflow[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="customized_external_new_forex_borrowing_cumulative_overflow" + repr(coordinate))
    return customized_external_new_forex_borrowing_cumulative_overflow


def _check_input8_sdr_stock(input8_sdr_stock: data.Input8SdrStock) -> data.Input8SdrStock:
    """Validate `input8_sdr_stock` before the model reads it."""
    data.INPUT8_SDR_STOCK.schema.validate(input8_sdr_stock)
    input8_sdr_stock = coerce_input_measure(
        input8_sdr_stock,
        dtype="float",
        series_id="input8_sdr_stock",
    )
    for coordinate in data.INPUT8_SDR_STOCK.required:
        require_input_domain(input8_sdr_stock[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="input8_sdr_stock" + repr(coordinate))
    return input8_sdr_stock


def _check_input3_old_debt_service(
    input3_old_debt_service: data.Input3OldDebtService,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3OldDebtService:
    """Validate `input3_old_debt_service` before the model reads it."""
    _active_schema = data.INPUT3_OLD_DEBT_SERVICE.schema if schema is None else schema
    _active_schema.validate(input3_old_debt_service)
    input3_old_debt_service = coerce_input_measure(
        input3_old_debt_service,
        dtype="float",
        series_id="input3_old_debt_service",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_old_debt_service[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_old_debt_service" + repr(coordinate))
    return input3_old_debt_service


def _check_input3_new_disbursements(
    input3_new_disbursements: data.Input3NewDisbursements,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3NewDisbursements:
    """Validate `input3_new_disbursements` before the model reads it."""
    _active_schema = data.INPUT3_NEW_DISBURSEMENTS.schema if schema is None else schema
    _active_schema.validate(input3_new_disbursements)
    input3_new_disbursements = coerce_input_measure(
        input3_new_disbursements,
        dtype="float",
        series_id="input3_new_disbursements",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_new_disbursements[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_new_disbursements" + repr(coordinate))
    return input3_new_disbursements


def _check_input3_domestic_outstanding_of_existing_debt(
    input3_domestic_outstanding_of_existing_debt: data.Input3DomesticOutstandingOfExistingDebt,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3DomesticOutstandingOfExistingDebt:
    """Validate `input3_domestic_outstanding_of_existing_debt` before the model reads it."""
    _active_schema = data.INPUT3_DOMESTIC_OUTSTANDING_OF_EXISTING_DEBT.schema if schema is None else schema
    _active_schema.validate(input3_domestic_outstanding_of_existing_debt)
    input3_domestic_outstanding_of_existing_debt = coerce_input_measure(
        input3_domestic_outstanding_of_existing_debt,
        dtype="float",
        series_id="input3_domestic_outstanding_of_existing_debt",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_domestic_outstanding_of_existing_debt[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_domestic_outstanding_of_existing_debt" + repr(coordinate))
    return input3_domestic_outstanding_of_existing_debt


def _check_input3_domestic_o_w_st(
    input3_domestic_o_w_st: data.Input3DomesticOWSt,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3DomesticOWSt:
    """Validate `input3_domestic_o_w_st` before the model reads it."""
    _active_schema = data.INPUT3_DOMESTIC_O_W_ST.schema if schema is None else schema
    _active_schema.validate(input3_domestic_o_w_st)
    input3_domestic_o_w_st = coerce_input_measure(
        input3_domestic_o_w_st,
        dtype="float",
        series_id="input3_domestic_o_w_st",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_domestic_o_w_st[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_domestic_o_w_st" + repr(coordinate))
    return input3_domestic_o_w_st


def _check_input3_domestic_interest_payment_from_existing_debt(
    input3_domestic_interest_payment_from_existing_debt: data.Input3DomesticInterestPaymentFromExistingDebt,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3DomesticInterestPaymentFromExistingDebt:
    """Validate `input3_domestic_interest_payment_from_existing_debt` before the model reads it."""
    _active_schema = data.INPUT3_DOMESTIC_INTEREST_PAYMENT_FROM_EXISTING_DEBT.schema if schema is None else schema
    _active_schema.validate(input3_domestic_interest_payment_from_existing_debt)
    input3_domestic_interest_payment_from_existing_debt = coerce_input_measure(
        input3_domestic_interest_payment_from_existing_debt,
        dtype="float",
        series_id="input3_domestic_interest_payment_from_existing_debt",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_domestic_interest_payment_from_existing_debt[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_domestic_interest_payment_from_existing_debt" + repr(coordinate))
    return input3_domestic_interest_payment_from_existing_debt


def _check_input3_domestic_principal_payment_from_existing_debt(
    input3_domestic_principal_payment_from_existing_debt: data.Input3DomesticPrincipalPaymentFromExistingDebt,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3DomesticPrincipalPaymentFromExistingDebt:
    """Validate `input3_domestic_principal_payment_from_existing_debt` before the model reads it."""
    _active_schema = data.INPUT3_DOMESTIC_PRINCIPAL_PAYMENT_FROM_EXISTING_DEBT.schema if schema is None else schema
    _active_schema.validate(input3_domestic_principal_payment_from_existing_debt)
    input3_domestic_principal_payment_from_existing_debt = coerce_input_measure(
        input3_domestic_principal_payment_from_existing_debt,
        dtype="float",
        series_id="input3_domestic_principal_payment_from_existing_debt",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_domestic_principal_payment_from_existing_debt[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_domestic_principal_payment_from_existing_debt" + repr(coordinate))
    return input3_domestic_principal_payment_from_existing_debt


def _check_input3_domestic_new_gross_disbursement(
    input3_domestic_new_gross_disbursement: data.Input3DomesticNewGrossDisbursement,
    *,
    schema: TensorSchema | None = None,
) -> data.Input3DomesticNewGrossDisbursement:
    """Validate `input3_domestic_new_gross_disbursement` before the model reads it."""
    _active_schema = data.INPUT3_DOMESTIC_NEW_GROSS_DISBURSEMENT.schema if schema is None else schema
    _active_schema.validate(input3_domestic_new_gross_disbursement)
    input3_domestic_new_gross_disbursement = coerce_input_measure(
        input3_domestic_new_gross_disbursement,
        dtype="float",
        series_id="input3_domestic_new_gross_disbursement",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(input3_domestic_new_gross_disbursement[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="input3_domestic_new_gross_disbursement" + repr(coordinate))
    return input3_domestic_new_gross_disbursement


def _check_current_year(current_year: int | str) -> int | str:
    """Validate `current_year` before the model reads it."""
    current_year = coerce_input_measure(current_year, dtype="int", series_id="current_year")
    require_input_domain(current_year, {"between": {"min": 1990, "max": 2100}}, series_id="current_year")
    return current_year


def _check_input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations(
    input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations: float | str,
) -> float | str:
    """Validate `input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations` before the model reads it."""
    input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations = coerce_input_measure(
        input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations,
        dtype="float",
        series_id="input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations",
    )
    require_input_domain(input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations, {"real_between": {"min": 0}}, series_id="input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations")
    return input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations


def _check_input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations(
    input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations: float | str,
) -> float | str:
    """Validate `input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations` before the model reads it."""
    input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations = coerce_input_measure(
        input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations,
        dtype="float",
        series_id="input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations",
    )
    require_input_domain(input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations, {"real_between": {"min": 0}}, series_id="input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations")
    return input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations


def _check_input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations(
    input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations: float | str,
) -> float | str:
    """Validate `input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations` before the model reads it."""
    input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations = coerce_input_measure(
        input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations,
        dtype="float",
        series_id="input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations",
    )
    require_input_domain(input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations, {"real_between": {"min": 0}}, series_id="input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations")
    return input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations


def _check_ci_summary_debt_carrying_capacity(
    ci_summary_debt_carrying_capacity: str | Unset,
) -> str | Unset:
    """Validate `ci_summary_debt_carrying_capacity` before the model reads it."""
    if ci_summary_debt_carrying_capacity is UNSET:
        return ci_summary_debt_carrying_capacity
    ci_summary_debt_carrying_capacity = coerce_input_measure(
        ci_summary_debt_carrying_capacity,
        dtype="string",
        series_id="ci_summary_debt_carrying_capacity",
    )
    require_input_domain(ci_summary_debt_carrying_capacity, {"enum": frozenset({"Medium", "Strong", "Weak"})}, series_id="ci_summary_debt_carrying_capacity")
    return ci_summary_debt_carrying_capacity


def _check_ci_summary_components_by_year(
    ci_summary_components_by_year: data.CiSummaryComponentsByYear | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.CiSummaryComponentsByYear | Unset:
    """Validate `ci_summary_components_by_year` before the model reads it."""
    if ci_summary_components_by_year is UNSET:
        return ci_summary_components_by_year
    _active_schema = data.CI_SUMMARY_COMPONENTS_BY_YEAR.schema if schema is None else schema
    _active_schema.validate(ci_summary_components_by_year)
    ci_summary_components_by_year = coerce_input_measure(
        ci_summary_components_by_year,
        dtype="float",
        series_id="ci_summary_components_by_year",
    )
    for coordinate in _active_schema.domain:
        if ci_summary_components_by_year[coordinate] is UNSET:
            continue
        require_input_domain(ci_summary_components_by_year[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="ci_summary_components_by_year" + repr(coordinate))
    return ci_summary_components_by_year


def _check_in7_resfin_shares(
    in7_resfin_shares: data.In7ResfinShares | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.In7ResfinShares | Unset:
    """Validate `in7_resfin_shares` before the model reads it."""
    if in7_resfin_shares is UNSET:
        return in7_resfin_shares
    _active_schema = data.IN7_RESFIN_SHARES.schema if schema is None else schema
    _active_schema.validate(in7_resfin_shares)
    in7_resfin_shares = coerce_input_measure(
        in7_resfin_shares,
        dtype="float",
        series_id="in7_resfin_shares",
    )
    for coordinate in _active_schema.domain:
        if in7_resfin_shares[coordinate] is UNSET:
            continue
        require_input_domain(in7_resfin_shares[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="in7_resfin_shares" + repr(coordinate))
    return in7_resfin_shares


def _check_in7_resfin_ext_mlt(
    in7_resfin_ext_mlt: data.In7ResfinExtMlt | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.In7ResfinExtMlt | Unset:
    """Validate `in7_resfin_ext_mlt` before the model reads it."""
    if in7_resfin_ext_mlt is UNSET:
        return in7_resfin_ext_mlt
    _active_schema = data.IN7_RESFIN_EXT_MLT.schema if schema is None else schema
    _active_schema.validate(in7_resfin_ext_mlt)
    in7_resfin_ext_mlt = coerce_input_measure(
        in7_resfin_ext_mlt,
        dtype="float",
        series_id="in7_resfin_ext_mlt",
    )
    for coordinate in _active_schema.domain:
        if in7_resfin_ext_mlt[coordinate] is UNSET:
            continue
        require_input_domain(in7_resfin_ext_mlt[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="in7_resfin_ext_mlt" + repr(coordinate))
    return in7_resfin_ext_mlt


def _check_in7_resfin_dom_mlt(
    in7_resfin_dom_mlt: data.In7ResfinDomMlt | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.In7ResfinDomMlt | Unset:
    """Validate `in7_resfin_dom_mlt` before the model reads it."""
    if in7_resfin_dom_mlt is UNSET:
        return in7_resfin_dom_mlt
    _active_schema = data.IN7_RESFIN_DOM_MLT.schema if schema is None else schema
    _active_schema.validate(in7_resfin_dom_mlt)
    in7_resfin_dom_mlt = coerce_input_measure(
        in7_resfin_dom_mlt,
        dtype="float",
        series_id="in7_resfin_dom_mlt",
    )
    for coordinate in _active_schema.domain:
        if in7_resfin_dom_mlt[coordinate] is UNSET:
            continue
        require_input_domain(in7_resfin_dom_mlt[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="in7_resfin_dom_mlt" + repr(coordinate))
    return in7_resfin_dom_mlt


def _check_in7_resfin_dom_st_interest(
    in7_resfin_dom_st_interest: data.In7ResfinDomStInterest | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.In7ResfinDomStInterest | Unset:
    """Validate `in7_resfin_dom_st_interest` before the model reads it."""
    if in7_resfin_dom_st_interest is UNSET:
        return in7_resfin_dom_st_interest
    _active_schema = data.IN7_RESFIN_DOM_ST_INTEREST.schema if schema is None else schema
    _active_schema.validate(in7_resfin_dom_st_interest)
    in7_resfin_dom_st_interest = coerce_input_measure(
        in7_resfin_dom_st_interest,
        dtype="float",
        series_id="in7_resfin_dom_st_interest",
    )
    for coordinate in _active_schema.domain:
        if in7_resfin_dom_st_interest[coordinate] is UNSET:
            continue
        require_input_domain(in7_resfin_dom_st_interest[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="in7_resfin_dom_st_interest" + repr(coordinate))
    return in7_resfin_dom_st_interest


def _check_ci_summary_gdp_us_dollars_billions(
    ci_summary_gdp_us_dollars_billions: data.CiSummaryGdpUsDollarsBillions | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.CiSummaryGdpUsDollarsBillions | Unset:
    """Validate `ci_summary_gdp_us_dollars_billions` before the model reads it."""
    if ci_summary_gdp_us_dollars_billions is UNSET:
        return ci_summary_gdp_us_dollars_billions
    _active_schema = data.CI_SUMMARY_GDP_US_DOLLARS_BILLIONS.schema if schema is None else schema
    _active_schema.validate(ci_summary_gdp_us_dollars_billions)
    ci_summary_gdp_us_dollars_billions = coerce_input_measure(
        ci_summary_gdp_us_dollars_billions,
        dtype="float",
        series_id="ci_summary_gdp_us_dollars_billions",
    )
    for coordinate in _active_schema.domain:
        if ci_summary_gdp_us_dollars_billions[coordinate] is UNSET:
            continue
        require_input_domain(ci_summary_gdp_us_dollars_billions[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="ci_summary_gdp_us_dollars_billions" + repr(coordinate))
    return ci_summary_gdp_us_dollars_billions


def _check_ci_summary_remittances_gross_us_dollars_billions(
    ci_summary_remittances_gross_us_dollars_billions: data.CiSummaryRemittancesGrossUsDollarsBillions | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.CiSummaryRemittancesGrossUsDollarsBillions | Unset:
    """Validate `ci_summary_remittances_gross_us_dollars_billions` before the model reads it."""
    if ci_summary_remittances_gross_us_dollars_billions is UNSET:
        return ci_summary_remittances_gross_us_dollars_billions
    _active_schema = data.CI_SUMMARY_REMITTANCES_GROSS_US_DOLLARS_BILLIONS.schema if schema is None else schema
    _active_schema.validate(ci_summary_remittances_gross_us_dollars_billions)
    ci_summary_remittances_gross_us_dollars_billions = coerce_input_measure(
        ci_summary_remittances_gross_us_dollars_billions,
        dtype="float",
        series_id="ci_summary_remittances_gross_us_dollars_billions",
    )
    for coordinate in _active_schema.domain:
        if ci_summary_remittances_gross_us_dollars_billions[coordinate] is UNSET:
            continue
        require_input_domain(ci_summary_remittances_gross_us_dollars_billions[coordinate], {"real_between": {"min": -1000000000000000.0, "max": 1000000000000000.0}}, series_id="ci_summary_remittances_gross_us_dollars_billions" + repr(coordinate))
    return ci_summary_remittances_gross_us_dollars_billions


def _check_custom_ext_average_interest_rate_new_debt_by_row(
    custom_ext_average_interest_rate_new_debt_by_row: data.CustomExtAverageInterestRateNewDebtByRow | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.CustomExtAverageInterestRateNewDebtByRow | Unset:
    """Validate `custom_ext_average_interest_rate_new_debt_by_row` before the model reads it."""
    if custom_ext_average_interest_rate_new_debt_by_row is UNSET:
        return custom_ext_average_interest_rate_new_debt_by_row
    _active_schema = data.CUSTOM_EXT_AVERAGE_INTEREST_RATE_NEW_DEBT_BY_ROW.schema if schema is None else schema
    _active_schema.validate(custom_ext_average_interest_rate_new_debt_by_row)
    custom_ext_average_interest_rate_new_debt_by_row = coerce_input_measure(
        custom_ext_average_interest_rate_new_debt_by_row,
        dtype="float",
        series_id="custom_ext_average_interest_rate_new_debt_by_row",
    )
    return custom_ext_average_interest_rate_new_debt_by_row


def _check_in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row(
    in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row: data.In7ResfinAvgNominalInterestRateNewBorrowingUsdByRow | Unset,
    *,
    schema: TensorSchema | None = None,
) -> data.In7ResfinAvgNominalInterestRateNewBorrowingUsdByRow | Unset:
    """Validate `in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row` before the model reads it."""
    if in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row is UNSET:
        return in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row
    _active_schema = data.IN7_RESFIN_AVG_NOMINAL_INTEREST_RATE_NEW_BORROWING_USD_BY_ROW.schema if schema is None else schema
    _active_schema.validate(in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row)
    in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row = coerce_input_measure(
        in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row,
        dtype="float",
        series_id="in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row",
    )
    for coordinate in _active_schema.domain:
        if in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row[coordinate] is UNSET:
            continue
        require_input_domain(in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row" + repr(coordinate))
    return in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row


def _check_ci_summary_medium(
    ci_summary_medium: data.CiSummaryMedium | Unset,
) -> data.CiSummaryMedium | Unset:
    """Validate `ci_summary_medium` before the model reads it."""
    if ci_summary_medium is UNSET:
        return ci_summary_medium
    data.CI_SUMMARY_MEDIUM.schema.validate(ci_summary_medium)
    ci_summary_medium = coerce_input_measure(
        ci_summary_medium,
        dtype="string",
        series_id="ci_summary_medium",
    )
    for coordinate in data.CI_SUMMARY_MEDIUM.required:
        if ci_summary_medium[coordinate] is UNSET:
            continue
        require_input_domain(ci_summary_medium[coordinate], {"enum": frozenset({"Medium", "Strong", "Weak"})}, series_id="ci_summary_medium" + repr(coordinate))
    return ci_summary_medium


def _check_pv_base_input_output_cumulative(
    pv_base_input_output_cumulative: data.PvBaseInputOutputCumulative,
    *,
    schema: TensorSchema | None = None,
) -> data.PvBaseInputOutputCumulative:
    """Validate `pv_base_input_output_cumulative` before the model reads it."""
    _active_schema = data.PV_BASE_INPUT_OUTPUT_CUMULATIVE.schema if schema is None else schema
    _active_schema.validate(pv_base_input_output_cumulative)
    pv_base_input_output_cumulative = coerce_input_measure(
        pv_base_input_output_cumulative,
        dtype="float",
        series_id="pv_base_input_output_cumulative",
    )
    for coordinate in _active_schema.domain:
        require_input_domain(pv_base_input_output_cumulative[coordinate], {"real_between": {"min": 0, "max": 1000000000000000.0}}, series_id="pv_base_input_output_cumulative" + repr(coordinate))
    return pv_base_input_output_cumulative


CHECKS = {
    "cpia_year_headers": _check_cpia_year_headers,
    "cpia_ifs_code": _check_cpia_ifs_code,
    "cpia_score_by_year": _check_cpia_score_by_year,
    "blend_ibrd_group_a_pricing": _check_blend_ibrd_group_a_pricing,
    "blend_sofr_swap_curve": _check_blend_sofr_swap_curve,
    "classification_cpia_reported_codes": _check_classification_cpia_reported_codes,
    "classification_cpia_reported_years": _check_classification_cpia_reported_years,
    "classification_cpia_reported_values": _check_classification_cpia_reported_values,
    "classification_growth_reported_codes": _check_classification_growth_reported_codes,
    "classification_growth_reported_years": _check_classification_growth_reported_years,
    "classification_growth_reported_values": _check_classification_growth_reported_values,
    "classification_growth_actual_codes": _check_classification_growth_actual_codes,
    "classification_growth_actual_years": _check_classification_growth_actual_years,
    "classification_growth_actual_values": _check_classification_growth_actual_values,
    "classification_reserves_reported_codes": _check_classification_reserves_reported_codes,
    "classification_reserves_reported_years": _check_classification_reserves_reported_years,
    "classification_reserves_reported_values": _check_classification_reserves_reported_values,
    "classification_reserves_actual_codes": _check_classification_reserves_actual_codes,
    "classification_reserves_actual_years": _check_classification_reserves_actual_years,
    "classification_reserves_actual_values": _check_classification_reserves_actual_values,
    "classification_remittances_reported_codes": _check_classification_remittances_reported_codes,
    "classification_remittances_reported_years": _check_classification_remittances_reported_years,
    "classification_remittances_reported_values": _check_classification_remittances_reported_values,
    "classification_remittances_actual_codes": _check_classification_remittances_actual_codes,
    "classification_remittances_actual_years": _check_classification_remittances_actual_years,
    "classification_remittances_actual_values": _check_classification_remittances_actual_values,
    "classification_world_growth_reported_codes": _check_classification_world_growth_reported_codes,
    "classification_world_growth_reported_years": _check_classification_world_growth_reported_years,
    "classification_world_growth_reported_values": _check_classification_world_growth_reported_values,
    "classification_ifs_code": _check_classification_ifs_code,
    "classification_iso_alpha3": _check_classification_iso_alpha3,
    "classification_country_name": _check_classification_country_name,
    "classification_classification_final": _check_classification_classification_final,
    "classification_classification_current_vintage": _check_classification_classification_current_vintage,
    "classification_classification_previous_vintage": _check_classification_classification_previous_vintage,
    "classification_classification_final_previous": _check_classification_classification_final_previous,
    "classification_current_ci_score_current_vintage": _check_classification_current_ci_score_current_vintage,
    "classification_current_ci_score_previous_vintage": _check_classification_current_ci_score_previous_vintage,
    "classification_current_ci_score_2_vintages_ago": _check_classification_current_ci_score_2_vintages_ago,
    "classification_current_cpia": _check_classification_current_cpia,
    "classification_current_growth": _check_classification_current_growth,
    "classification_current_reserves": _check_classification_current_reserves,
    "classification_current_remittances": _check_classification_current_remittances,
    "classification_current_world_growth": _check_classification_current_world_growth,
    "classification_growth_memo_primary": _check_classification_growth_memo_primary,
    "classification_growth_memo_secondary": _check_classification_growth_memo_secondary,
    "classification_reserves_memo": _check_classification_reserves_memo,
    "classification_remittances_memo": _check_classification_remittances_memo,
    "classification_ci_score_2018_oct": _check_classification_ci_score_2018_oct,
    "classification_ci_class_2018_oct": _check_classification_ci_class_2018_oct,
    "classification_ci_components_share": _check_classification_ci_components_share,
    "classification_ci_components_contribution": _check_classification_ci_components_contribution,
    "data_rem_year_headers": _check_data_rem_year_headers,
    "data_rem_ifs_code": _check_data_rem_ifs_code,
    "data_rem_by_year": _check_data_rem_by_year,
    "data_gdpusd_year_headers": _check_data_gdpusd_year_headers,
    "data_gdpusd_country_code": _check_data_gdpusd_country_code,
    "data_gdpusd_by_year": _check_data_gdpusd_by_year,
    "data_gdpusd_ifs_code": _check_data_gdpusd_ifs_code,
    "input4_interest_rate": _check_input4_interest_rate,
    "input4_grace_period": _check_input4_grace_period,
    "input4_loan_maturity": _check_input4_loan_maturity,
    "input4_disbursements": _check_input4_disbursements,
    "input4_instrument_names": _check_input4_instrument_names,
    "input4_blend_variant": _check_input4_blend_variant,
    "input4_blend_scale_key": _check_input4_blend_scale_key,
    "input5_grace_period": _check_input5_grace_period,
    "input5_interest_rate_on_domestic_debt": _check_input5_interest_rate_on_domestic_debt,
    "input5_interest_rate_on_domestic_debt_fx_long": _check_input5_interest_rate_on_domestic_debt_fx_long,
    "input5_maturity": _check_input5_maturity,
    "input5_maturity_central_bank": _check_input5_maturity_central_bank,
    "input5_public_gfns_other_adjustment": _check_input5_public_gfns_other_adjustment,
    "input5_domestic_financing_source": _check_input5_domestic_financing_source,
    "input5_gfn_share": _check_input5_gfn_share,
    "start_working_language": _check_start_working_language,
    "country": _check_country,
    "first_projection_year": _check_first_projection_year,
    "discount_rate": _check_discount_rate,
    "external_domestic_debt_definition": _check_external_domestic_debt_definition,
    "fiscal_space_moderate_assessment_flag": _check_fiscal_space_moderate_assessment_flag,
    "fiscal_space_stock_band": _check_fiscal_space_stock_band,
    "fiscal_space_flow_band": _check_fiscal_space_flow_band,
    "contingent_liability_other_elements_pct_gdp": _check_contingent_liability_other_elements_pct_gdp,
    "contingent_liability_soe_debt_pct_gdp": _check_contingent_liability_soe_debt_pct_gdp,
    "contingent_liability_financial_market_pct_gdp": _check_contingent_liability_financial_market_pct_gdp,
    "ppp_capital_stock_shock_pct": _check_ppp_capital_stock_shock_pct,
    "customized_public_delta": _check_customized_public_delta,
    "blend_ida_new_floating_currency": _check_blend_ida_new_floating_currency,
    "input_1_rer_overvaluation": _check_input_1_rer_overvaluation,
    "customized_public_include_scenario": _check_customized_public_include_scenario,
    "input6_commodity_group_relevant": _check_input6_commodity_group_relevant,
    "input8_sdr_interest_historical": _check_input8_sdr_interest_historical,
    "input8_sdr_interest": _check_input8_sdr_interest,
    "input8_sdr_interest_rate": _check_input8_sdr_interest_rate,
    "input6_tailored_tests_enabled": _check_input6_tailored_tests_enabled,
    "input6_standard_size_threshold_mode": _check_input6_standard_size_threshold_mode,
    "input6_standard_interactions": _check_input6_standard_interactions,
    "input6_standard_user_defined_threshold": _check_input6_standard_user_defined_threshold,
    "input3_input_3_macro_gross_domestic_product_us_dollars": _check_input3_input_3_macro_gross_domestic_product_us_dollars,
    "input3_input_3_macro_real_gross_domestic_product": _check_input3_input_3_macro_real_gross_domestic_product,
    "input3_input_3_macro_u_s_deflator": _check_input3_input_3_macro_u_s_deflator,
    "input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p": _check_input3_input_3_macro_national_currency_per_u_s_dollar_e_o_p,
    "input3_input_3_macro_national_currency_per_u_s_dollar_p_a": _check_input3_input_3_macro_national_currency_per_u_s_dollar_p_a,
    "input3_input_3_macro_government_revenue_and_grants": _check_input3_input_3_macro_government_revenue_and_grants,
    "input3_input_3_macro_government_grants": _check_input3_input_3_macro_government_grants,
    "in3_macro_government_primary_expenditures_this_used_be": _check_in3_macro_government_primary_expenditures_this_used_be,
    "in3_macro_public_sector_liquid_assets_stock_e_g_cash": _check_in3_macro_public_sector_liquid_assets_stock_e_g_cash,
    "in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g": _check_in3_macro_liquid_financial_assets_used_meet_gfns_flow_e_g,
    "input3_input_3_macro_privatization_proceeds": _check_input3_input_3_macro_privatization_proceeds,
    "in3_macro_recognition_of_contingent_liab_e_g_bank": _check_in3_macro_recognition_of_contingent_liab_e_g_bank,
    "input3_input_3_macro_debt_relief_non_multilateral_hipc": _check_input3_input_3_macro_debt_relief_non_multilateral_hipc,
    "input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify": _check_input3_input_3_macro_other_debt_creating_or_reducing_flow_please_specify,
    "input3_input_3_macro_current_account": _check_input3_input_3_macro_current_account,
    "input3_input_3_macro_exports_of_goods_and_services": _check_input3_input_3_macro_exports_of_goods_and_services,
    "input3_input_3_macro_exports_commodity_fuel": _check_input3_input_3_macro_exports_commodity_fuel,
    "input3_input_3_macro_exports_commodity_non_fuel": _check_input3_input_3_macro_exports_commodity_non_fuel,
    "input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number": _check_input3_input_3_macro_imports_of_goods_and_services_enter_as_a_positive_number,
    "input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number": _check_input3_input_3_macro_imports_commodity_fuel_enter_as_a_positive_number,
    "input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number": _check_input3_input_3_macro_imports_commodity_non_fuel_enter_as_a_positive_number,
    "input3_input_3_macro_current_transfers_net": _check_input3_input_3_macro_current_transfers_net,
    "input3_input_3_macro_foreign_direct_investment": _check_input3_input_3_macro_foreign_direct_investment,
    "input3_input_3_external_debt_ppg_mlt_external_debt_outstanding": _check_input3_input_3_external_debt_ppg_mlt_external_debt_outstanding,
    "input3_input_3_external_debt_ppg_st_external_debt_outstanding": _check_input3_input_3_external_debt_ppg_st_external_debt_outstanding,
    "input3_input_3_external_debt_ppg_external_debt_interest_due": _check_input3_input_3_external_debt_ppg_external_debt_interest_due,
    "input3_input_3_external_debt_ppg_external_arrears": _check_input3_input_3_external_debt_ppg_external_arrears,
    "input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding": _check_input3_input_3_external_debt_private_sector_mlt_external_debt_outstanding,
    "input3_input_3_external_debt_private_sector_st_external_debt_outstanding": _check_input3_input_3_external_debt_private_sector_st_external_debt_outstanding,
    "input3_input_3_external_debt_private_external_debt_interest_due": _check_input3_input_3_external_debt_private_external_debt_interest_due,
    "input3_input_3_external_debt_private_mlt_external_debt_amortization_due": _check_input3_input_3_external_debt_private_mlt_external_debt_amortization_due,
    "input3_input_3_old_debt_service_total_principal_payment": _check_input3_input_3_old_debt_service_total_principal_payment,
    "customized_public_template_anchor": _check_customized_public_template_anchor,
    "customized_public_natural_disaster_year": _check_customized_public_natural_disaster_year,
    "customized_public_external_mlt_disbursement_profile": _check_customized_public_external_mlt_disbursement_profile,
    "customized_public_new_forex_borrowing_cumulative_overflow": _check_customized_public_new_forex_borrowing_cumulative_overflow,
    "customized_public_new_domestic_mlt_cumulative_overflow": _check_customized_public_new_domestic_mlt_cumulative_overflow,
    "customized_public_residual_overflow": _check_customized_public_residual_overflow,
    "customized_public_new_forex_debt_stock_initial": _check_customized_public_new_forex_debt_stock_initial,
    "customized_public_domestic_mlt_interest_initial": _check_customized_public_domestic_mlt_interest_initial,
    "customized_public_domestic_st_interest_initial": _check_customized_public_domestic_st_interest_initial,
    "customized_external_debt_profile_period": _check_customized_external_debt_profile_period,
    "customized_external_debt_profile_disbursement": _check_customized_external_debt_profile_disbursement,
    "customized_external_new_forex_borrowing_cumulative_overflow": _check_customized_external_new_forex_borrowing_cumulative_overflow,
    "input8_sdr_stock": _check_input8_sdr_stock,
    "input3_old_debt_service": _check_input3_old_debt_service,
    "input3_new_disbursements": _check_input3_new_disbursements,
    "input3_domestic_outstanding_of_existing_debt": _check_input3_domestic_outstanding_of_existing_debt,
    "input3_domestic_o_w_st": _check_input3_domestic_o_w_st,
    "input3_domestic_interest_payment_from_existing_debt": _check_input3_domestic_interest_payment_from_existing_debt,
    "input3_domestic_principal_payment_from_existing_debt": _check_input3_domestic_principal_payment_from_existing_debt,
    "input3_domestic_new_gross_disbursement": _check_input3_domestic_new_gross_disbursement,
    "current_year": _check_current_year,
    "input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations": _check_input6_standard_b1_real_gdp_growth_size_of_real_gdp_growth_shock_of_standard_deviations,
    "input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations": _check_input6_standard_b2_primary_balance_size_of_pb_gdp_shock_of_standard_deviations,
    "input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations": _check_input6_standard_b3_exports_size_of_exports_growth_shock_of_standard_deviations,
    "ci_summary_debt_carrying_capacity": _check_ci_summary_debt_carrying_capacity,
    "ci_summary_components_by_year": _check_ci_summary_components_by_year,
    "in7_resfin_shares": _check_in7_resfin_shares,
    "in7_resfin_ext_mlt": _check_in7_resfin_ext_mlt,
    "in7_resfin_dom_mlt": _check_in7_resfin_dom_mlt,
    "in7_resfin_dom_st_interest": _check_in7_resfin_dom_st_interest,
    "ci_summary_gdp_us_dollars_billions": _check_ci_summary_gdp_us_dollars_billions,
    "ci_summary_remittances_gross_us_dollars_billions": _check_ci_summary_remittances_gross_us_dollars_billions,
    "custom_ext_average_interest_rate_new_debt_by_row": _check_custom_ext_average_interest_rate_new_debt_by_row,
    "in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row": _check_in7_resfin_avg_nominal_interest_rate_new_borrowing_usd_by_row,
    "ci_summary_medium": _check_ci_summary_medium,
    "pv_base_input_output_cumulative": _check_pv_base_input_output_cumulative,
}
