from .trend import TrendAnalyzer
from ..standards.iec60422_trends import TREND_LIMITS

class IEC60422Engine:

    @staticmethod
    def evaluate_sample(sample: dict, rules: dict):
        results = {}

        for param, value in sample.items():
            if param not in rules:
                continue

            levels = rules[param]

            for level, (min_v, max_v) in list(levels.items())[1:]:
                if min_v <= value < max_v:
                    results[param] = level.upper()

        return results

    @staticmethod
    def evaluate_history(history: list, rules: dict):
        final_result = {}

        for record in history:
            sample_result = IEC60422Engine.evaluate_sample(
                record["values"], rules
            )

            for param, status in sample_result.items():
                if param not in final_result:
                    final_result[param] = status
                else:
                    if status == "ACTION":
                        final_result[param] = "ACTION"
                    elif status == "ATTENTION" and final_result[param] == "NORMAL":
                        final_result[param] = "ATTENTION"

        return final_result

    @staticmethod
    def evaluate_trends(history: list):
        trend_result = {}

        for param in history[0]["values"].keys():
            slope = TrendAnalyzer.calculate_slope(history, param)
            limit = TREND_LIMITS.get(param)

            if limit and slope > limit:
                trend_result[param] = {
                    "slope": slope,
                    "trend_status": "DANGEROUS"
                }
            else:
                trend_result[param] = {
                    "slope": slope,
                    "trend_status": "STABLE"
                }

        return trend_result