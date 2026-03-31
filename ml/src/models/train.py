from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


@dataclass
class TrainConfig:
    target_column: str
    output_model_path: Path


def train_baseline_model(df: pd.DataFrame, config: TrainConfig) -> None:
    features: pd.DataFrame = df.drop(columns=[config.target_column])
    target: pd.Series = df[config.target_column]

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(features, target)

    config.output_model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, config.output_model_path)
