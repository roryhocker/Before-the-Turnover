# Reproduction instructions

The notebook was executed successfully from start to finish in a fresh Python 3.12.16 environment on macOS on December 18, 2026. The resulting prediction dataset and coaching-review summary matched the original results with relative and absolute numerical tolerances of 1e-8. See [REPRODUCTION_RESULTS.md](REPRODUCTION_RESULTS.md).

## 1. Obtain the SkillCorner data separately

Project code and research documentation are provided in this repository. The competition data are not included.

Clone the public SkillCorner repository into a separate directory:

```bash
git clone https://github.com/SkillCorner/opendata.git "$HOME/skillcorner-opendata"
git -C "$HOME/skillcorner-opendata" checkout --detach 4340d274572876239c154c90bc507a9b3250a656
```

If you already have the data, use the matching revision and set the corresponding data path. Ensure that match files are present under data/matches, rather than just Git LFS pointers if applicable. The commit above is the revision reported by the local data repository during reproduction; the raw files were not independently hashed.

## 2. Set up a fresh Python environment

Open Terminal in this project's directory. Use Python 3.12 (the tested version is 3.12.16). If necessary, replace python3.12 below with the path to your Python 3.12 interpreter.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
python -m pip check
python -m ipykernel install --prefix "$VIRTUAL_ENV" --name btt-clean
```

Check that dependency installation succeeded and that pip check reports no broken requirements.

## 3. Set the input and output directories

```bash
export SKILLCORNER_DATA_DIR="$HOME/skillcorner-opendata/data/matches"
export BTT_OUTPUT_DIR="$PWD/clean_outputs"
ls -ld "$SKILLCORNER_DATA_DIR"
mkdir -p "$BTT_OUTPUT_DIR"
```

Adjust SKILLCORNER_DATA_DIR to the actual location of your downloaded matches. Use an empty clean_outputs directory for the fresh run. The notebook reads data from the configured input directory and writes results to the configured output directory.

## 4. Execute the notebook

```bash
python -m nbconvert --to notebook --execute Before_The_Turnover.ipynb \
  --output Before_The_Turnover.executed.ipynb \
  --output-dir "$BTT_OUTPUT_DIR" \
  --ExecutePreprocessor.kernel_name=btt-clean \
  --ExecutePreprocessor.timeout=1800 \
  --ExecutePreprocessor.allow_errors=False
```

Wait for the command to finish. Successful execution writes an executed notebook under clean_outputs. A traceback must be investigated.

## 5. Check the numerical results

```bash
python verify_reproduction.py clean_outputs
```

Expected primary results:

| Metric | Expected |
|---|---:|
| Modelled turnovers | 494 |
| Matches | 20 |
| Baseline MAE (meters) | 13.6812 |
| Enhanced MAE (meters) | 13.2747 |
| Baseline R² | 0.0823 |
| Enhanced R² | 0.1236 |
| Relative MAE improvement (%) | 2.97 |
| Baseline review precision (%) | 37.068966 |
| Enhanced review precision (%) | 44.827586 |
| Baseline high-progression turnovers identified | 43 |
| Enhanced high-progression turnovers identified | 52 |

The script checks the metrics to tolerances appropriate for the displayed precision; this is distinct from the original full-dataframe comparison, which passed at 1e-8. Review all notebook outputs for consistency, including the tactical case studies. Numerical differences should be investigated rather than suppressed.

## 6. Data and environment notes

The successful December 18 test used Python 3.12.16 on macOS. Other platforms and versions have not been independently tested. The data remain subject to SkillCorner's applicable data terms. Do not commit the data, the virtual environment, or generated analysis files to this repository.
