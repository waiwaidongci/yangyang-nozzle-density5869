"""Handoff criterion for 喷嘴挤出轮廓密度标定."""


RULE = {"metric": 'median_log_density', "operator": '>=', "threshold": -3.3,
        "success_action": 'register_extrusion_envelope', "fallback_action": 'repeat_nozzle_calibration'}


def handoff(result):
    value = result["metrics"][RULE["metric"]]
    eligible = value >= RULE["threshold"]
    return {
        **RULE, "observed": value, "eligible": eligible,
        "action": RULE["success_action"] if eligible else RULE["fallback_action"],
        "review_ids": [row["id"] for row in result["records"] if row["review"]],
    }
