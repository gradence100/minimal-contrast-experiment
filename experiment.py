import copy
from dataclasses import dataclass

@dataclass
class ExperimentResult:
    variable_name: str
    control_value: object
    treatment_value: object
    control_metrics: dict
    treatment_metrics: dict

class ContrastExperiment:
    def __init__(self, fixed_params, variable_name, control_value, treatment_value, measure_fn):
        self.fixed_params = fixed_params
        self.variable_name = variable_name
        self.control_value = control_value
        self.treatment_value = treatment_value
        self.measure_fn = measure_fn

    def run(self):
        control_params = copy.deepcopy(self.fixed_params)
        control_params[self.variable_name] = self.control_value
        control_metrics = self.measure_fn(**control_params)

        treatment_params = copy.deepcopy(self.fixed_params)
        treatment_params[self.variable_name] = self.treatment_value
        treatment_metrics = self.measure_fn(**treatment_params)

        return ExperimentResult(
            variable_name=self.variable_name,
            control_value=self.control_value,
            treatment_value=self.treatment_value,
            control_metrics=control_metrics,
            treatment_metrics=treatment_metrics,
        )
