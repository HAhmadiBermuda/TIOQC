class TrendAnalyzer:

    @staticmethod
    def calculate_slope(history: list, parameter: str):
        """
        very simple linear trend:
        (last_value - first_value) / number_of_intervals
        """
        if len(history) < 2:
            return 0

        first = history[0]["values"][parameter]
        last = history[-1]["values"][parameter]
        intervals = len(history) - 1

        return (last - first) / intervals