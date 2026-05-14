def generate_report(results: list[dict], config: dict) -> None:
    """
    Takes episode results and prints a summary report.
    Mirrors CostNav's cost breakdown structure (Table 6).
    """
    num_episodes = len(results)

    # --- Aggregate results ---
    total_profit = sum(r["profit"] for r in results)
    total_revenue = sum(r["revenue"] for r in results)

    avg_profit = total_profit / num_episodes
    avg_revenue = total_revenue / num_episodes
    avg_electricity = sum(r["electricity"] for r in results) / num_episodes
    avg_service_compensation = sum(r["service_compensation"] for r in results) / num_episodes
    avg_pedestrian = sum(r["pedestrian"] for r in results) / num_episodes
    avg_repair = sum(r["repair"] for r in results) / num_episodes
    avg_total_cost = sum(r["total_cost"] for r in results) / num_episodes

    # --- Event counts ---
    collisions = sum(1 for r in results if "collision" in r["events"])
    spills = sum(1 for r in results if "spill" in r["events"])
    timeouts = sum(1 for r in results if "timeout" in r["events"])
    successes = sum(
        1 for r in results
        if "collision" not in r["events"]
        and "spill" not in r["events"]
        and "timeout" not in r["events"]
    )

    # --- CAPEX & BEP ---
    total_capex = config["hardware_cost"] + config["data_collection_cost"]
    contribution_margin = avg_revenue - avg_total_cost

    if contribution_margin > 0:
        bep = total_capex / contribution_margin
        bep_str = f"{bep:,.0f} runs"
    else:
        bep_str = "Never (negative contribution margin)"

    # --- Print report ---
    print("=" * 55)
    print("         COSTNAV SIMULATION REPORT")
    print("=" * 55)

    print(f"\nEpisodes run:         {num_episodes}")
    print(f"Successful:           {successes} ({successes/num_episodes*100:.1f}%)")
    print(f"Collisions:           {collisions} ({collisions/num_episodes*100:.1f}%)")
    print(f"Food spills:          {spills} ({spills/num_episodes*100:.1f}%)")
    print(f"Timeouts:             {timeouts} ({timeouts/num_episodes*100:.1f}%)")

    print(f"\n--- Cost Breakdown (avg per run) ---")
    print(f"  Electricity:        ${avg_electricity:.4f}")
    print(f"  Service comp:       ${avg_service_compensation:.2f}")
    print(f"  Pedestrian:         ${avg_pedestrian:.2f}")
    print(f"  Repair:             ${avg_repair:.4f}")
    print(f"  Total OPEX:         ${avg_total_cost:.2f}")

    print(f"\n--- Profitability ---")
    print(f"  Revenue/run:        ${avg_revenue:.2f}")
    print(f"  Contribution margin:${contribution_margin:.2f}/run")
    print(f"  Break-even point:   {bep_str}")

    print(f"\n--- CAPEX ---")
    print(f"  Hardware:           ${config['hardware_cost']:,.2f}")
    print(f"  Data collection:    ${config['data_collection_cost']:,.2f}")
    print(f"  Total CAPEX:        ${total_capex:,.2f}")

    print("=" * 55)