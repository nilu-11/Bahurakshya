from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd


def load_model(path: Path) -> Any:
    return joblib.load(path)


def predict(model: Any, features: pd.DataFrame) -> list[float]:
    predictions = model.predict(features)
    return [float(x) for x in predictions]
