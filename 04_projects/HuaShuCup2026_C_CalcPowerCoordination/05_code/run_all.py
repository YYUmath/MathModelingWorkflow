from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


PROJECT_CODE_DIR = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="华数杯2026 C题问题一至四及统一稳定性检验可复现流程")
    parser.add_argument("--data-dir", type=Path, default=None, help="官方附件数据目录；省略时使用项目默认目录")
    parser.add_argument("--milp-time-limit", type=float, default=180.0)
    parser.add_argument("--question", choices=["q1", "q2", "q3", "q4", "all"], default="all")
    args = parser.parse_args()

    q1_steps = [
        "run_q1_forecast_eda.py",
        "run_q1_periodicity_analysis.py",
        "run_q1_prescreened_model_selection.py",
        "run_q1_formal.py",
    ]
    q2_steps = [
        "run_q2_data_audit.py",
        "run_q2_small_exact_validation.py",
        "run_q2_capacity_feasible_baseline.py",
        "run_q2_full_carbon_heuristic.py",
        "run_q2_epsilon_alns_frontier.py",
        "run_q2_output_report.py",
        "run_q2_mechanism_visuals.py",
    ]
    q3_steps = [
        "run_q3_data_audit.py",
        "run_q3_storage_optimization.py",
        "run_q3_visuals.py",
    ]
    q4_steps = [
        "run_q4_data_audit.py",
        "run_q4_small_exact_validation.py",
        "run_q4_joint_coordinator.py",
        "run_q4_scenarios.py",
        "run_q4_visuals.py",
        "run_q4_output_completion.py",
    ]
    # 稳定性检验依赖四问的正式结果，故只在 --question all 时执行。
    stability_steps = [
        "run_q1_stability_analysis.py",
        "run_optimization_stability_analysis.py",
    ]
    steps = (
        ([] if args.question not in {"q1", "all"} else q1_steps)
        + ([] if args.question not in {"q2", "all"} else q2_steps)
        + ([] if args.question not in {"q3", "all"} else q3_steps)
        + ([] if args.question not in {"q4", "all"} else q4_steps)
        + ([] if args.question != "all" else stability_steps)
    )
    for script_name in steps:
        command = [sys.executable, str(PROJECT_CODE_DIR / script_name)]
        # 两个稳定性脚本基于本项目已审计的正式结果与其同源默认附件运行，
        # 当前不接收 --data-dir；避免在总入口中传入未声明参数。
        if args.data_dir is not None and script_name not in stability_steps:
            command += ["--data-dir", str(args.data_dir)]
        if script_name == "run_q1_formal.py":
            command += ["--milp-time-limit", str(args.milp_time_limit)]
        if script_name == "run_q2_full_carbon_heuristic.py":
            command += ["--max-options", "8", "--local-passes", "10"]
        label = "[Q1]" if script_name in q1_steps or script_name == "run_q1_stability_analysis.py" else "[Q2]" if script_name in q2_steps else "[Q3]" if script_name in q3_steps else "[Q4]" if script_name in q4_steps else "[STABILITY]"
        print(label, script_name)
        subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
