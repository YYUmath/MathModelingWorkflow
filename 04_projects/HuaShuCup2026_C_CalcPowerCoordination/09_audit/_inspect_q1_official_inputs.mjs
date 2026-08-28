import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const base = String.raw`E:\华数杯\2026年第七届华数杯数学建模竞赛赛题\C题 面向算电协同的多目标调度优化研究\附件数据`;

const sources = [
  ["workload", "workload_trace.xlsx", "Sheet1"],
  ["gpu", "GPU_information.xlsx", "GPU中心基础情况"],
  ["latency", "network_latency.xlsx", "network_latency"],
  ["power", "power_mapping.xlsx", "任务功率映射"],
  ["region_time", "region_time_data.xlsx", "region_time_data"],
];

function rowsFrom(values) {
  const [header, ...body] = values;
  return body
    .filter((row) => row.some((v) => v !== null && v !== "" && v !== undefined))
    .map((row) => Object.fromEntries(header.map((key, i) => [String(key), row[i]])));
}

const loaded = {};
for (const [key, file, sheetName] of sources) {
  const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(`${base}\\${file}`));
  const sheet = workbook.worksheets.getItem(sheetName);
  const used = sheet.getUsedRange(true);
  const values = used.values;
  loaded[key] = rowsFrom(values);
  console.log(JSON.stringify({
    kind: "source",
    key,
    file,
    sheet: sheetName,
    rowCount: loaded[key].length,
    columns: values[0],
    sample: loaded[key].slice(0, 3),
  }));
}

const tasks = loaded.workload;
const gpu = loaded.gpu;
const latency = loaded.latency;
const power = loaded.power;
const regionTime = loaded.region_time;

const byTypeMode = {};
const byTypeSensitivity = {};
for (const row of tasks) {
  const key = `${row.TaskType}|${row.ExecutionMode}`;
  byTypeMode[key] = (byTypeMode[key] || 0) + 1;
  const sensitivityKey = `${row.TaskType}|${row.DelaySensitivity}`;
  byTypeSensitivity[sensitivityKey] = (byTypeSensitivity[sensitivityKey] || 0) + 1;
}

const regionNames = [...new Set(gpu.map((r) => String(r.Region)))].sort();
const latencyPairs = new Set(latency.map((r) => `${r.FromRegion}|${r.ToRegion}`));
const rt = tasks.filter((r) => r.TaskType === "RealTimeInference");
const flexible = tasks.filter((r) => r.TaskType !== "RealTimeInference");
const durationHours = (r) => Number(r.EstimatedDuration_min) / 60;

const checks = {
  task_count: tasks.length,
  task_id_unique: new Set(tasks.map((r) => r.TaskID)).size === tasks.length,
  arrival_range: [Math.min(...tasks.map((r) => Number(r.ArrivalHour))), Math.max(...tasks.map((r) => Number(r.ArrivalHour)))],
  task_type_execution_mode_counts: byTypeMode,
  task_type_delay_sensitivity_counts: byTypeSensitivity,
  delay_sensitivity_present: tasks.every((r) => r.DelaySensitivity !== null && r.DelaySensitivity !== "" && r.DelaySensitivity !== undefined),
  delay_sensitivity_levels: [...new Set(tasks.map((r) => String(r.DelaySensitivity)))].sort(),
  realtime_earliest_equals_arrival: rt.every((r) => Number(r.EarliestStartHour) === Number(r.ArrivalHour)),
  flexible_earliest_not_before_arrival: flexible.every((r) => Number(r.EarliestStartHour) >= Number(r.ArrivalHour)),
  positive_gpu_demand: tasks.every((r) => Number(r.GPU_Demand) > 0),
  positive_duration: tasks.every((r) => Number(r.EstimatedDuration_min) > 0),
  valid_latest_finish: tasks.every((r) => Number(r.LatestFinishHour) >= Number(r.EarliestStartHour) + durationHours(r) - 1e-9),
  latest_finish_at_most_2406: tasks.every((r) => Number(r.LatestFinishHour) <= 2406),
  workload_regions_valid: tasks.every((r) => regionNames.includes(String(r.SourceRegion))),
  gpu_region_count: regionNames.length,
  available_gpu_positive: gpu.every((r) => Number(r.Available_GPU) > 0),
  available_not_over_total: gpu.every((r) => Number(r.Available_GPU) <= Number(r.Total_GPU)),
  it_and_facility_limits_positive: gpu.every((r) => Number(r.Max_IT_Power_MW) > 0 && Number(r.Max_Facility_Power_MW) > 0 && Number(r.PUE) > 0),
  latency_pair_count: latencyPairs.size,
  latency_complete_directed_matrix: latencyPairs.size === regionNames.length ** 2,
  latency_regions_valid: latency.every((r) => regionNames.includes(String(r.FromRegion)) && regionNames.includes(String(r.ToRegion))),
  latency_nonnegative: latency.every((r) => Number(r.NetworkLatency_ms) >= 0),
  latency_self_values_ms: Object.fromEntries(
    latency
      .filter((r) => r.FromRegion === r.ToRegion)
      .map((r) => [String(r.FromRegion), Number(r.NetworkLatency_ms)]),
  ),
  power_mapping_unique_types: new Set(power.map((r) => String(r.TaskType))).size === power.length,
  power_mapping_covers_tasks: [...new Set(tasks.map((r) => String(r.TaskType)))].every((k) => power.some((r) => String(r.TaskType) === k)),
  power_mapping_positive: power.every((r) => Number(r.GPU_Power_MW_per_EquivalentGPU) > 0),
  region_time_rows: regionTime.length,
  region_time_region_hour_unique: new Set(regionTime.map((r) => `${r.Region}|${r.Hour}`)).size === regionTime.length,
  region_time_complete_0_2406: regionNames.every((region) => {
    const hours = new Set(regionTime.filter((r) => String(r.Region) === region).map((r) => Number(r.Hour)));
    return hours.size === 2407 && [...Array(2407).keys()].every((h) => hours.has(h));
  }),
  non_ai_load_present_nonnegative: regionTime.every((r) => Number.isFinite(Number(r.NonAI_IT_Load_MW)) && Number(r.NonAI_IT_Load_MW) >= 0),
};

console.log(JSON.stringify({ kind: "checks", checks }, null, 2));
