#!/usr/bin/env python3
import sys
from experiment import ContrastExperiment

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <experiment_file>")
        sys.exit(1)
    exp_path = sys.argv[1]
    spec = {}
    with open(exp_path, encoding="utf-8") as f:
        code = compile(f.read(), exp_path, "exec")
        exec(code, spec)
    exp = ContrastExperiment(
        fixed_params=spec.get("FIXED_PARAMS", {}),
        variable_name=spec["VARIABLE_NAME"],
        control_value=spec["CONTROL_VALUE"],
        treatment_value=spec["TREATMENT_VALUE"],
        measure_fn=spec["MEASURE_FN"],
    )
    result = exp.run()
    from reporter import print_report
    print_report(result)

if __name__ == "__main__":
    main()
