"""Generate the deterministic synthetic observation batch."""
import numpy as np


def observation(i, rng):
    excursion = 1 if i in (15, 60, 120) else 0
    return {"width_mm": rng.normal(0.43 + excursion * 0.25, 0.017),
            "width_cv": max(0.004, rng.normal(0.048 + excursion * 0.11, 0.012))}


def sample_rows():
    rng = np.random.default_rng(568)
    rows = []
    for i in range(180):
        measurements = observation(i, rng)
        values = {key: value.item() if isinstance(value, np.generic) else value for key, value in measurements.items()}
        rows.append({"id": f"nozzle--{i + 1:03d}", **values})
    return rows
