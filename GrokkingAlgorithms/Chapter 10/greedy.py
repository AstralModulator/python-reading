import math


def find_station_combination(
    stations: dict[str, set[str]], to_cover: set[str]
) -> set[str]:
    """
    Finds the combination of stations that covers the desired states through a simple greedy algorithm.
    """

    station = set()
    covered = set()
    station_coverage = stations.copy()
    while to_cover != covered:
        largest = -math.inf
        largest_key = ""
        for key, value in station_coverage.items():
            if largest < len(value) and not value.issubset(covered):
                largest = len(value)
                largest_key = key
        station.add(largest_key)
        covered.update(station_coverage[largest_key])
        del station_coverage[largest_key]
    return station


if __name__ == "__main__":
    stations = {}
    stations["kone"] = set(["id", "nv", "ut"])
    stations["ktwo"] = set(["wa", "id", "mt"])
    stations["kthree"] = set(["or", "nv", "ca"])
    stations["kfour"] = set(["nv", "ut"])
    stations["kfive"] = set(["ca", "az"])
    to_cover = set(["mt", "wa", "or", "id", "nv", "ut", "ca", "az"])
    station_comb = find_station_combination(stations, to_cover)
    print(station_comb)
