import numpy as np
import pandas as pd

rng = np.random.default_rng()

def simulate_one_game(p1_ft: float, p2_ft: float, n_shots: int):
    p1_score = rng.binomial(n_shots, p1_ft)
    p2_score = rng.binomial(n_shots, p2_ft)

    if p1_score > p2_score:
        winner = "Player 1"
    elif p2_score > p1_score:
        winner = "Player 2"
    else:
        winner = "Draw"

    return p1_score, p2_score, winner

def run_simulations(p1_ft: float, p2_ft: float, n_shots: int, n_sims: int):
    if not (0 <= p1_ft <= 1 and 0 <= p2_ft <= 1):
        raise ValueError("FT% must be decimals between 0 and 1.")
    if not (1 <= n_shots <= 100):
        raise ValueError("Shots must be between 1 and 100.")
    if not (1 <= n_sims <= 1000):
        raise ValueError("Simulations must be between 1 and 1000.")

    rows = []
    for game in range(1, n_sims + 1):
        p1_score, p2_score, winner = simulate_one_game(p1_ft, p2_ft, n_shots)
        rows.append({
            "Game": game,
            "Player 1 Score": p1_score,
            "Player 2 Score": p2_score,
            "Winner": winner
        })

    details_df = pd.DataFrame(rows)

    counts = details_df["Winner"].value_counts().reindex(
        ["Player 1", "Player 2", "Draw"], fill_value=0
    )

    summary_df = pd.DataFrame({
        "Result": ["Player 1 Wins", "Player 2 Wins", "Draw"],
        "Count": [counts["Player 1"], counts["Player 2"], counts["Draw"]]
    })

    return summary_df, details_df

