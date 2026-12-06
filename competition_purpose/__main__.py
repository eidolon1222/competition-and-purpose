"""Command-line entry point; all computations are local and deterministic."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .commitment_runner import run_commitment
from .games import PrisonersDilemma
from .investment_runner import run_investment
from .runner import run_baselines, run_sweep, write_json
from .selection import rational
from .purpose_runner import run_purpose
from .storage_runner import run_storage
from .renewal_runner import run_renewal
from .reputation_runner import run_reputation
from .mixing_runner import run_mixing
from .verification_runner import run_verification


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Conditional models of competition and purpose; no empirical claims.")
    subcommands = parser.add_subparsers(dest="command", required=True)
    descriptions = {"run": "Run selection baselines", "sweep": "Sweep assumed costs and benefits", "invest": "Compute exact recurring-spending allocation frontiers",
                    "storage": "Test the removable storage bottleneck exactly",
                    "purpose": "Compare fixed and proportional recurring-purpose requirements exactly",
                    "commitment": "Enumerate pure support in the shared commitment game",
                    "renewal": "Compare pure public support in the voluntary renewal game",
                    "reputation": "Compare pure noisy-signal renewal support under discretion and commitment",
                    "mixing": "Compute exact mixed-strategy support for noisy renewal",
                    "verification": "Compare the payoff support for costly report purchase"}
    for name, description in descriptions.items():
        command = subcommands.add_parser(name, help=description)
        command.add_argument("--config", required=True, type=Path)
        command.add_argument("--output", required=True, type=Path)
    game = subcommands.add_parser("game", help="Check a repeated-game cooperation incentive exactly")
    game.add_argument("--discount", default="1/2")
    game.add_argument("--temptation", default="5")
    game.add_argument("--reward", default="3")
    game.add_argument("--punishment", default="1")
    game.add_argument("--sucker", default="0")
    game.add_argument("--output", type=Path, help="Optional JSON file")
    args = parser.parse_args(argv)
    try:
        if args.command in descriptions:
            runner = {"run": run_baselines, "sweep": run_sweep, "invest": run_investment, "storage": run_storage, "purpose": run_purpose, "commitment": run_commitment, "renewal": run_renewal, "reputation": run_reputation, "mixing": run_mixing, "verification": run_verification}[args.command]
            summary = runner(args.config, args.output)
            print(json.dumps({"status": summary["status"], "output": str(args.output)}, sort_keys=True))
        else:
            pd = PrisonersDilemma(args.temptation, args.reward, args.punishment, args.sucker)
            discount = rational(args.discount, "discount")
            cooperative, deviating = pd.cooperation_and_deviation_values(discount)
            result = {
                "model": "infinite repeated prisoner's dilemma with perfect public monitoring and grim trigger",
                "payoffs_exact": {k: str(getattr(pd, k)) for k in ("temptation", "reward", "punishment", "sucker")},
                "discount_exact": str(discount),
                "threshold_exact": str(pd.grim_trigger_threshold),
                "cooperation_value_exact": str(cooperative),
                "one_shot_deviation_value_exact": str(deviating),
                "cooperation_incentive_satisfied": pd.grim_trigger_supported(discount),
                "punishment_credible_in_stage_game": True,
                "interpretation": "Checks incentives for a specified strategy; does not establish equilibrium selection, noisy robustness, or real-world coordination.",
            }
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                write_json(args.output, result)
            print(json.dumps(result, indent=2, sort_keys=True))
    except (ValueError, OSError, OverflowError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

