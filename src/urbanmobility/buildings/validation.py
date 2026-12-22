"""Check input assumptions"""

from collections.abc import Sequence

import geopandas as gpd
import pandas as pd


def validate_geodataframe(
    gdf: gpd.GeoDataFrame,
    name: str,
) -> None:
    """Validate basic GeoDataFrame assumptions."""

    if not isinstance(gdf, gpd.GeoDataFrame):
        raise TypeError(f"{name} must be a GeoDataFrame")

    if "geometry" not in gdf.columns:
        raise ValueError(f"{name} is missing a geometry column.")

    if gdf.geometry.is_empty.any():
        raise ValueError(f"{name} contains empty geometries.")

    if not gdf.geometry.is_valid.all():
        raise ValueError(f"{name} contains invalid geometries.")


def validate_columns(
    gdf: gpd.GeoDataFrame | pd.DataFrame,
    columns: list[str],
    name: str,
) -> None:
    """Validate that required columns exist."""

    missing = [col for col in columns if col not in gdf.columns]

    if missing:
        raise KeyError(f"Missing columns in {name}: {missing}")


def validate_districts(
    districts: gpd.GeoDataFrame,
    district_col: str,
) -> None:
    """Validate district GeoDataFrame."""

    validate_geodataframe(
        districts,
        "districts",
    )

    validate_columns(
        districts,
        [district_col],
        "districts",
    )


def validate_building_data(
    buildings: gpd.GeoDataFrame,
    districts: gpd.GeoDataFrame,
    district_col: str,
) -> None:
    """Validate GeoDataFrames used for building analysis."""

    validate_geodataframe(
        buildings,
        "buildings",
    )

    validate_districts(
        districts,
        district_col,
    )

    validate_columns(
        buildings,
        [district_col],
        "buildings",
    )


def validate_indicators(
    gdf: gpd.GeoDataFrame,
    indicators: Sequence[str],
) -> None:
    """Validate required indicator columns."""

    missing = [col for col in indicators if col not in gdf.columns]

    if missing:
        raise KeyError(f"Missing indicator columns: {missing}")


def validate_districts_exist(
    gdf: gpd.GeoDataFrame,
    districts: Sequence[str],
    district_col: str,
) -> None:
    """Validate requested districts exist.

    Checks the index when it is already set to ``district_col`` (as with the
    output of ``calculate_building_indicators``), otherwise checks the column.
    """

    available = gdf.index if gdf.index.name == district_col else gdf[district_col]
    missing = [d for d in districts if d not in available.unique()]

    if missing:
        raise KeyError(f"Districts not found: {missing}")


def validate_building_plot_data(
    buildings: gpd.GeoDataFrame,
    district_col: str,
    type_col: str,
) -> None:
    """Validate data required for building type plots."""

    validate_geodataframe(
        buildings,
        "buildings",
    )

    validate_columns(
        buildings,
        [district_col, type_col],
        "buildings",
    )
