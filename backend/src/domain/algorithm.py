"""Fit a reference density, then score independently held-out extrusion strands."""
import numpy as np
from sklearn.neighbors import KernelDensity
from sklearn.preprocessing import StandardScaler

from src.domain.numeric import matrix, number


def evaluate(rows, params):
    readings = matrix(rows, ["width_mm", "width_cv"])
    test = np.arange(len(rows)) % 5 == 0
    scale = StandardScaler().fit(readings[~test])
    if np.any(scale.var_ < 1e-12):
        raise ValueError("Density calibration requires variation in width and width CV.")
    reference, challenge = scale.transform(readings[~test]), scale.transform(readings[test])
    model = KernelDensity(kernel="gaussian", bandwidth=params.bandwidth).fit(reference)
    scores = model.score_samples(challenge)
    level = float(np.quantile(model.score_samples(reference), 0.05))
    return {
        "metrics": {"median_log_density": number(np.median(scores)), "outside_fraction": number(np.mean(scores < level))},
        "diagnostics": {
            "log_density_lower_bound": number(level), "bandwidth_standardized": params.bandwidth,
            "feature_centers": list(map(number, scale.mean_)), "feature_scales": list(map(number, scale.scale_)),
        },
        "records": [
            {"id": rows[idx]["id"], "log_density": number(score), "width_mm": rows[idx]["width_mm"],
             "width_cv": rows[idx]["width_cv"], "review": bool(score < level)}
            for idx, score in zip(np.flatnonzero(test), scores)
        ],
    }
