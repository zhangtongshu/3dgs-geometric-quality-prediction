from __future__ import annotations


def label_from_error(error: float, measurable_error_max: float, caution_error_max: float) -> str:
    if error <= measurable_error_max:
        return "measurable"
    if error <= caution_error_max:
        return "caution"
    return "not_recommended"


def risk_type_from_label(label: str) -> str:
    if label == "measurable":
        return "low_risk"
    if label == "caution":
        return "quality_warning"
    return "high_error_risk"
