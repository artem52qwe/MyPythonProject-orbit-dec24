import statistics


def process(values):
    """Сумма и среднее."""
    return (sum(values), statistics.mean(values))
