"""
Performance benchmarks used throughout fAIrway.

Every analyzer compares player performance
against these values.
"""
from dataclasses import dataclass


# ---------------------------------------------------------
# Dashboard
# ---------------------------------------------------------

@dataclass(frozen=True)
class DashboardBenchmarks:

    target_handicap: float = 18


# ---------------------------------------------------------
# Tee Game
# ---------------------------------------------------------
@dataclass(frozen=True)
class TeeGameBenchmarks:

    # Driver distance (metres)
    driver_distance: float = 210

    # Fairways hit (%)
    fairways_hit: float = 55


# ---------------------------------------------------------
# Approach
# ---------------------------------------------------------

@dataclass(frozen=True)
class ApproachBenchmarks:

    gir: float = 20

    green_reached: float = 55


# ---------------------------------------------------------
# Putting
# ---------------------------------------------------------

@dataclass(frozen=True)
class PuttingBenchmarks:

    putts: float = 36

    three_putts: float = 2


# ---------------------------------------------------------
# Scoring
# ---------------------------------------------------------

@dataclass(frozen=True)
class ScoringBenchmarks:

    average_score: float = 90

    average_vs_par: float = 18

    par3_average: float = 3.7

    par4_average: float = 4.9

    par5_average: float = 5.7


# ---------------------------------------------------------
# Trends
# ---------------------------------------------------------

@dataclass(frozen=True)
class TrendBenchmarks:

    improving: float = 0.0


# ---------------------------------------------------------
# Benchmarks
# ---------------------------------------------------------

@dataclass(frozen=True)
class Benchmarks:

    dashboard: DashboardBenchmarks = DashboardBenchmarks()

    tee_game: TeeGameBenchmarks = TeeGameBenchmarks()

    approach: ApproachBenchmarks = ApproachBenchmarks()

    putting: PuttingBenchmarks = PuttingBenchmarks()

    scoring: ScoringBenchmarks = ScoringBenchmarks()

    trends: TrendBenchmarks = TrendBenchmarks()


BENCHMARKS = Benchmarks()
