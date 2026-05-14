import typer
import yaml
from simulator import run_simulation
from reporter import generate_report

app = typer.Typer()


@app.command()
def main(
    config_path: str = typer.Option("config.yaml", "--config", help="Path to config file"),
    episodes: int = typer.Option(None, "--episodes", help="Override number of episodes in config"),
    workers: int = typer.Option(None, "--workers", help="Override number of parallel workers"),
):
    """
    CostNav Simulator - Economic evaluation of delivery robot navigation.
    Based on CostNav paper (arxiv 2511.20216) by WoRV / MAUM.AI
    """

    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)

    # Apply overrides if provided
    if episodes:
        config["num_episodes"] = episodes
    if workers:
        config["max_workers"] = workers

    print(f"\nRunning {config['num_episodes']} episodes with {config['max_workers']} workers...")
    print(f"Config: {config_path}\n")

    # Run simulation
    results = run_simulation(config_path)

    # Generate report
    generate_report(results, config)


if __name__ == "__main__":
    app()