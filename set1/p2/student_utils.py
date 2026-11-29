PASSING_AVERAGE = 75


def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(grades):
    return "PASSED" if compute_average(grades) >= PASSING_AVERAGE else "FAILED"
