# BAHURAKSHA

BAHURAKSHA is a predictive flood and landslide early warning platform for Nepal's Bagmati River Basin.  
It integrates hydrometeorological data ingestion, geospatial processing, machine learning forecasting, HEC-RAS automation, and a web dashboard for risk visualization and alerting.

## Monorepo Structure

- backend: FastAPI service for APIs, health checks, and model-serving endpoints
- ml: Model training and inference code (PyTorch, XGBoost)
- pipeline: Data ingestion, preprocessing, and APScheduler-based jobs
- hec_ras: HEC-RAS automation scripts using ras-commander
- sar: Sentinel-1 SAR processing with Google Earth Engine Python API
- dashboard: Next.js + Leaflet frontend scaffold
- data: raw, processed, models, outputs
- notebooks: EDA and experiments
- tests: test suites for backend, ML, and pipelines

## Prerequisites

- Python 3.11
- Node.js 20+ (for dashboard)
- Docker + Docker Compose
- Google Earth Engine access
- Supabase project credentials

## Setup

1. Create virtual environment and install Python dependencies:
   - python -m venv .venv
   - .venv\Scripts\activate
   - pip install -r requirements.txt

2. Configure environment variables:
   - copy .env.example to .env
   - fill in required values

3. Start local services:
   - docker compose up --build

4. Run API locally (optional without Docker):
   - uvicorn backend.app.main:app --reload

5. Run scheduler locally (optional):
   - python -m pipeline.scheduler.run_scheduler

6. Frontend scaffold:
   - cd dashboard
   - npm install
   - npm run dev

## Phase Overview

1. Data Foundation
   - Integrate DHM and satellite sources
   - Build robust ingestion and validation

2. Geospatial & SAR Processing
   - Process Sentinel-1 SAR and terrain/hydro layers
   - Generate flood and landslide features

3. Forecasting Models
   - Train flood and landslide risk models
   - Validate and calibrate thresholds

4. Hydrodynamic Simulation
   - Automate HEC-RAS workflows
   - Fuse simulated and learned predictions

5. Alerting & Dashboard
   - Serve risk maps and forecasts through FastAPI
   - Deliver public and operator views via Next.js + Leaflet
   - Integrate SMS/notification channels

## Notes

- Keep heavy datasets and model binaries out of Git.
- Use tests as new modules are added.
- Prefer typed, modular code with clear interfaces.
