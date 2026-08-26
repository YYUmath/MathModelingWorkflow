"""问题三：官方输入审计与基线指标构造。

严格按附件一的边界：给定 AI/非 AI IT 负荷，问题三不重新调度任务，
只为后续储能协同优化提供固定的设施负荷、储能边界和可比较的官方基线。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = PROJECT_ROOT / "data_raw"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q3_data_audit"
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q3_data_audit"
AUDIT_DIR = PROJECT_ROOT / "09_audit"

REGION_TIME_COLUMNS = {
    "Hour", "Region", "ElectricityPrice_CNY_per_MWh", "SellPrice_CNY_per_MWh",
    "CarbonIntensity_tCO2_per_MWh", "AvailableRenewable_MW", "IT_Load_MW",
    "Total_Load_MW", "GridPurchase_MW", "GridCharge_MW", "GridSell_MW",
    "NetGridImport_MW", "SOC_MWh", "ChargePower_MW", "DischargePower_MW",
    "Baseline_AI_IT_Load_MW", "NonAI_IT_Load_MW", "DataPeriod",
}
STORAGE_COLUMNS = {
    "Region", "StorageCapacity_MWh", "MinSOC_MWh", "InitialSOC_MWh",
    "MaxChargePower_MW", "MaxDischargePower_MW", "ChargeEfficiency",
    "DischargeEfficiency", "SellLimit_MW", "MaxGridImport_MW", "MaxGridExport_MW",
    "SOC_State_Convention",
}


def load_inputs(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    rt_path = data_dir / "region_time_data.xlsx"
    st_path = data_dir / "storage_information.xlsx"
    gpu_path = data_dir / "GPU_information.xlsx"
    if not rt_path.exists() or not st_path.exists() or not gpu_path.exists():
        raise FileNotFoundError("问题三所需的 region_time_data.xlsx、storage_information.xlsx 或 GPU_information.xlsx 不存在")
    return (
        pd.read_excel(rt_path, sheet_name="region_time_data"),
        pd.read_excel(st_path, sheet_name="storage_information"),
        pd.read_excel(gpu_path, sheet_name="GPU中心基础情况"),
    )


def make_q3_load_table(region_time: pd.DataFrame, gpu: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """以 GPU_information.xlsx 的官方 PUE 构造问题三唯一允许使用的固定设施负荷。"""
    rt = region_time.copy()
    if not {"Region", "PUE"}.issubset(gpu.columns):
        raise ValueError("GPU_information.xlsx 缺少 Region 或 PUE 字段")
    pue = gpu[["Region", "PUE"]].copy()
    if pue.Region.duplicated().any() or pue.PUE.isna().any() or (pue.PUE <= 1).any():
        raise ValueError("官方区域 PUE 不唯一、缺失或不合理")
    rt = rt.merge(pue, on="Region", how="left", validate="many_to_one")
    if rt.PUE.isna().any():
        raise ValueError("region_time_data 存在 GPU_information 中未定义 PUE 的区域")
    rt["Given_IT_Load_MW"] = rt["Baseline_AI_IT_Load_MW"] + rt["NonAI_IT_Load_MW"]
    rt["Q3_Facility_Load_MW"] = rt["Given_IT_Load_MW"] * rt["PUE"]
    rt["OfficialTotalLoadGap_MW"] = rt["Q3_Facility_Load_MW"] - rt["Total_Load_MW"]
    # Main-period load fields are stored to four decimals while the two IT components
    # retain six decimals; 5.1e-5 MW is therefore a rounding residual, not a model gap.
    if not np.allclose(rt["Q3_Facility_Load_MW"], rt["Total_Load_MW"], atol=1e-4, rtol=0):
        raise ValueError("给定 IT 负荷乘反推 PUE 未复现官方 Total_Load_MW，请停止后续优化")
    return rt, pue


def summarize_baseline(rt: pd.DataFrame) -> pd.DataFrame:
    """以原始表给出的储能运行作为问题三的比较基线；单位按一小时粒度折算。"""
    result = []
    for region, g in rt.groupby("Region", sort=True):
        net = g["NetGridImport_MW"].to_numpy(float)
        # 售电价为零的区域仍保留通用成本口径，以便与优化方案逐时一一比较。
        cost = float((g["GridPurchase_MW"] * g["ElectricityPrice_CNY_per_MWh"]
                      - g["GridSell_MW"] * g["SellPrice_CNY_per_MWh"]).sum())
        carbon = float((g["GridPurchase_MW"] * g["CarbonIntensity_tCO2_per_MWh"]).sum())
        result.append({
            "Region": region,
            "Hours": int(len(g)),
            "BaselineCost_CNY": cost,
            "BaselineCarbon_tCO2": carbon,
            "PeakNetGridImport_MW": float(net.max()),
            "MeanNetGridImport_MW": float(net.mean()),
            "StdNetGridImport_MW": float(net.std(ddof=0)),
            "MeanFacilityLoad_MW": float(g["Q3_Facility_Load_MW"].mean()),
            "PeakFacilityLoad_MW": float(g["Q3_Facility_Load_MW"].max()),
            "OfficialTerminalSOC_MWh": float(g.loc[g["Hour"] == 2406, "SOC_MWh"].iloc[0]),
        })
    result = pd.DataFrame(result)
    total = {
        "Region": "AllRegions",
        "Hours": int(len(rt)),
        "BaselineCost_CNY": float(result["BaselineCost_CNY"].sum()),
        "BaselineCarbon_tCO2": float(result["BaselineCarbon_tCO2"].sum()),
        "PeakNetGridImport_MW": float(rt.groupby("Hour")["NetGridImport_MW"].sum().max()),
        "MeanNetGridImport_MW": float(rt.groupby("Hour")["NetGridImport_MW"].sum().mean()),
        "StdNetGridImport_MW": float(rt.groupby("Hour")["NetGridImport_MW"].sum().std(ddof=0)),
        "MeanFacilityLoad_MW": float(rt.groupby("Hour")["Q3_Facility_Load_MW"].sum().mean()),
        "PeakFacilityLoad_MW": float(rt.groupby("Hour")["Q3_Facility_Load_MW"].sum().max()),
        "OfficialTerminalSOC_MWh": float("nan"),
    }
    return pd.concat([result, pd.DataFrame([total])], ignore_index=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    region_time, storage, gpu = load_inputs(args.data_dir)
    missing_rt = sorted(REGION_TIME_COLUMNS - set(region_time.columns))
    missing_st = sorted(STORAGE_COLUMNS - set(storage.columns))
    if missing_rt or missing_st:
        raise ValueError(f"官方字段缺失：region_time={missing_rt}; storage={missing_st}")
    if region_time[["Region", "Hour"]].duplicated().any():
        raise ValueError("region_time_data 的 Region-Hour 不唯一")
    regions = sorted(region_time["Region"].astype(str).unique())
    if len(regions) != 6 or sorted(storage["Region"].astype(str).unique()) != regions:
        raise ValueError("两个问题三输入文件的区域集合不一致或区域数不是 6")
    expected_hours = set(range(2407))
    if set(region_time["Hour"].astype(int).unique()) != expected_hours:
        raise ValueError("region_time_data 必须完整覆盖第 0--2406 小时")
    if not (region_time.groupby("Region")["Hour"].nunique() == 2407).all():
        raise ValueError("每个区域必须有完整的 2407 个小时")

    q3_load, pue = make_q3_load_table(region_time, gpu)
    summary = summarize_baseline(q3_load)
    storage_audit = storage.copy()
    storage_audit["InitialSOC_In_Bounds"] = storage_audit["InitialSOC_MWh"].between(
        storage_audit["MinSOC_MWh"], storage_audit["StorageCapacity_MWh"]
    )
    storage_audit["Efficiency_In_0_1"] = (
        storage_audit["ChargeEfficiency"].between(0, 1)
        & storage_audit["DischargeEfficiency"].between(0, 1)
    )
    storage_audit["Power_Bounds_Positive"] = (
        (storage_audit["MaxChargePower_MW"] > 0)
        & (storage_audit["MaxDischargePower_MW"] > 0)
        & (storage_audit["MaxGridImport_MW"] >= 0)
        & (storage_audit["MaxGridExport_MW"] >= 0)
    )
    params = storage.set_index("Region")
    q3_load["Baseline_LoadBalanceResidual_MW"] = (
        q3_load["GridPurchase_MW"] + q3_load["UsedRenewable_MW"]
        + q3_load["DischargePower_MW"] - q3_load["Total_Load_MW"]
        - q3_load["GridCharge_MW"]
    )
    q3_load["Baseline_RenewableResidual_MW"] = (
        q3_load["AvailableRenewable_MW"] - q3_load["UsedRenewable_MW"]
        - q3_load["RenewableCharge_MW"] - q3_load["GridSell_MW"]
        - q3_load["Curtailment_MW"]
    )
    q3_load["ChargePowerGap_MW"] = q3_load["ChargePower_MW"] - (
        q3_load["GridCharge_MW"] + q3_load["RenewableCharge_MW"]
    )
    q3_load = q3_load.join(params[["MinSOC_MWh", "StorageCapacity_MWh", "InitialSOC_MWh"]], on="Region")
    q3_load["SOC_In_Bounds"] = q3_load["SOC_MWh"].between(
        q3_load["MinSOC_MWh"] - 1e-6, q3_load["StorageCapacity_MWh"] + 1e-6
    )
    terminal = q3_load.loc[q3_load.Hour.eq(2406), ["Region", "SOC_MWh", "InitialSOC_MWh"]].copy()
    terminal["TerminalSOC_OK"] = terminal["SOC_MWh"] + 1e-6 >= terminal["InitialSOC_MWh"]

    q3_load.to_csv(PROCESSED_DIR / "q3_fixed_facility_load.csv", index=False, encoding="utf-8-sig")
    pue.to_csv(TABLE_DIR / "q3_derived_pue_audit.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(TABLE_DIR / "q3_official_baseline_metrics.csv", index=False, encoding="utf-8-sig")
    storage_audit.to_csv(TABLE_DIR / "q3_storage_parameter_audit.csv", index=False, encoding="utf-8-sig")
    schema = pd.DataFrame({
        "Dataset": ["region_time_data.xlsx"] * len(region_time.columns) + ["storage_information.xlsx"] * len(storage.columns),
        "Field": list(region_time.columns) + list(storage.columns),
        "Q3Role": [
            "时间/区域索引" if c in {"Hour", "Region"} else
            "固定设施负荷构造" if c in {"Baseline_AI_IT_Load_MW", "NonAI_IT_Load_MW", "IT_Load_MW", "Total_Load_MW"} else
            "外生电力参数" if c in {"ElectricityPrice_CNY_per_MWh", "SellPrice_CNY_per_MWh", "CarbonIntensity_tCO2_per_MWh", "AvailableRenewable_MW"} else
            "官方基线比较" if c in {"GridPurchase_MW", "GridCharge_MW", "GridSell_MW", "NetGridImport_MW", "SOC_MWh", "ChargePower_MW", "DischargePower_MW"} else
            "辅助字段"
            for c in region_time.columns
        ] + ["储能边界或效率" if c != "Region" else "区域索引" for c in storage.columns],
    })
    schema.to_csv(TABLE_DIR / "q3_input_field_contract.csv", index=False, encoding="utf-8-sig")

    audit = {
        "question": "Q3_storage_coordination",
        "regions": regions,
        "region_time_rows": int(len(region_time)),
        "hour_range": [int(region_time.Hour.min()), int(region_time.Hour.max())],
        "main_operation_hours": [0, 2399],
        "terminal_settlement_hours": [2400, 2405],
        "terminal_soc_hour": 2406,
        "given_load_formula": "Q3_Facility_Load_MW=(Baseline_AI_IT_Load_MW+NonAI_IT_Load_MW)*PUE; PUE来自GPU_information.xlsx",
        "pue_reproduces_official_total_load": True,
        "storage_initial_state": "InitialSOC_MWh is before Hour 0; SOC_MWh is end-of-hour",
        "terminal_requirement": "SOC(2406)>=InitialSOC_MWh",
        "storage_input_rows": int(len(storage)),
        "storage_bounds_pass": bool(storage_audit[["InitialSOC_In_Bounds", "Efficiency_In_0_1", "Power_Bounds_Positive"]].all().all()),
        "official_baseline_max_load_balance_residual_MW": float(q3_load["Baseline_LoadBalanceResidual_MW"].abs().max()),
        "official_baseline_max_renewable_balance_residual_MW": float(q3_load["Baseline_RenewableResidual_MW"].abs().max()),
        "official_baseline_max_charge_power_gap_MW": float(q3_load["ChargePowerGap_MW"].abs().max()),
        "official_baseline_soc_bounds_pass": bool(q3_load["SOC_In_Bounds"].all()),
        "official_baseline_terminal_soc_pass": bool(terminal["TerminalSOC_OK"].all()),
        "excluded_decisions": ["task migration", "task start time", "GPU allocation"],
        "allowed_decisions": ["storage charge/discharge", "grid purchase/sale", "renewable allocation"],
    }
    (AUDIT_DIR / "q3_official_input_audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(audit, ensure_ascii=False, indent=2))
    print("\n全区域官方基线指标：")
    print(summary.loc[summary.Region.eq("AllRegions")].to_string(index=False))


if __name__ == "__main__":
    main()
