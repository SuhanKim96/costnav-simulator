import yaml
import multiprocessing
from cost_model import run_episode


def load_config(config_path: str) -> dict:
    """
    Loads config.yaml and returns as a dictionary.
    """
    with open(config_path) as f:
        return yaml.safe_load(f)


def run_single_episode(config: dict) -> dict:
    """
    Wrapper for multiprocessing - runs a single episode.
    multiprocessing.Pool requires a top-level function.
    """
    return run_episode(config)


def run_simulation(config_path: str) -> list[dict]:
    """
    Runs all episodes in parallel and returns results.
    """
    config = load_config(config_path)
    num_episodes = config["num_episodes"]
    max_workers = config["max_workers"]

    # Create a list of config dicts - one per episode
    configs = [config] * num_episodes

    with multiprocessing.Pool(processes=max_workers) as pool:
        results = pool.map(run_single_episode, configs)

    return results