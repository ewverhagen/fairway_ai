from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.performance import PerformanceAnalyzer


db = Database()

repo = Repository(
    db
)


analyzer = PerformanceAnalyzer(
    repo
)


stats = analyzer.analyze()


print("PERFORMANCE")
print("----------------")

print(
    "Average score:",
    round(stats.average_score, 1)
)

print(
    "Average vs par:",
    round(stats.average_vs_par, 1)
)

print(
    "Par 3:",
    round(stats.par3_average, 1)
)

print(
    "Par 4:",
    round(stats.par4_average, 1)
)

print(
    "Par 5:",
    round(stats.par5_average, 1)
)

print()

print(
    "GIR:",
    round(stats.gir, 1),
    "%"
)

print(
    "Green reached:",
    round(stats.green_reached, 1),
    "%"
)

print()

print(
    "Driver:",
    round(stats.driver_distance, 1),
    "m"
)

print(
    "Putts:",
    round(stats.putts_per_round, 1)
)
