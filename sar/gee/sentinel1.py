from __future__ import annotations

import ee


def initialize_ee(project: str) -> None:
    ee.Initialize(project=project)


def sentinel1_collection(start_date: str, end_date: str, region: ee.Geometry) -> ee.ImageCollection:
    return (
        ee.ImageCollection("COPERNICUS/S1_GRD")
        .filterDate(start_date, end_date)
        .filterBounds(region)
        .filter(ee.Filter.eq("instrumentMode", "IW"))
    )
