# Experiment Power & Runtime Estimator

This project estimates required sample sizes, expected runtime, and the minimum detectable effect (MDE) for planned experiments before they launch.

## Supported planning questions

- How many users do we need per variant?
- Given current traffic, how long will the test run?
- With a fixed sample size, what effect size can we realistically detect?

## Run the example

```bash
cd /Users/rohanrajebhosale/Development/data\ ENGINEERING/experiment-platform/projects/power_runtime_estimator
PYTHONPATH=src python3 examples/sample_run.py
```

## Run tests

```bash
cd /Users/rohanrajebhosale/Development/data\ ENGINEERING/experiment-platform/projects/power_runtime_estimator
PYTHONPATH=src python3 -m unittest discover -s tests
```

