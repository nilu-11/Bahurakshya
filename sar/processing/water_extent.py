from __future__ import annotations

import ee


def derive_water_mask(image: ee.Image, threshold_db: float = -17.0) -> ee.Image:
    vv = image.select("VV")
    return vv.lt(threshold_db).rename("water_mask")
