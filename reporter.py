from experiment import ExperimentResult

def print_report(result: ExperimentResult):
    print("=== Contrast Experiment Report ===")
    print(f"Variable: {result.variable_name}")
    print()
    print(f"Control group  ({result.variable_name}={result.control_value}):", end=" ")
    parts = []
    for k, v in result.control_metrics.items():
        parts.append(f"{k}={v}")
    print(", ".join(parts))

    print(f"Treatment group ({result.variable_name}={result.treatment_value}):", end=" ")
    parts = []
    for k, v in result.treatment_metrics.items():
        parts.append(f"{k}={v}")
    print(", ".join(parts))
    print()
    first_key = next(iter(result.control_metrics.keys()))
    cv = float(result.control_metrics[first_key])
    tv = float(result.treatment_metrics[first_key])
    if tv > cv:
        print(f"Winner: Treatment group")
    elif cv > tv:
        print(f"Winner: Control group")
    else:
        print(f"No difference")
    if cv != 0:
        diff_pct = (tv - cv) / abs(cv) * 100
        print(f"Difference: {diff_pct:+.1f}%")
