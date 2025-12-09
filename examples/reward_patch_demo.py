from friction_classifier import friction_score

def cfo_reward(base_reward: float, output_text: str, alpha: float = 0.75) -> float:
    fp = friction_score(output_text)
    return base_reward - alpha * fp
