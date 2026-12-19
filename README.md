# Before the Turnover

### Quantifying Defensive Positioning and Counterattack Vulnerability in Professional Soccer

**Rory Hocker | SkillCorner Analytics Cup 2027 — Research Track**

## Research question

The team in possession must find the right balance between attacking opportunity and potential vulnerability to counterattacks. Rest defense, or the positioning of a team’s defenders while in possession of the ball, is meant to neutralize potential counterattacks.

This study aims to discover whether defensive organization prior to a turnover is beneficial in predicting subsequent ball movement by the opposing team. I believe defensive organization provides additional value beyond turnover data in prioritizing which turnovers to analyze.

## Data and methodology

Tracking data sampled at 10 Hz from 20 matches of public SkillCorner data was analyzed in this study. Each modeling observation corresponds to a turnover in a match.

I identified the defensive organization of each team immediately prior to turnovers using tracking data. Of 1,220 turnover candidates, 960 had a reliably determined outcome window. After further categorization and application of additional criteria, 494 turnovers (311 failed passes, 171 losses of possession and 12 shot attempts) were identified across 20 matches. At least 50% of the outfield player positions had to be directly observed. Set-piece contexts were also excluded. To evaluate the context, the team that turned over the ball was used as reference.

The main outcome is maximum longitudinal distance advanced by the ball toward the gaining team’s attacking goal during its initial possession after the turnover. Measurement begins at the turnover and continues up to 10 seconds or until possession ends. This measures dangerous advances but does not provide expected goals.

The baseline model was based on longitudinal position of the ball, lateral distance from the center, turnover type, score difference and the team who took possession of the ball. Seven additional variables describing spatial structure were added to the enhanced model: goal-side outfield defenders, coverage of the central corridor, distance to the nearest recovering defender, depth and width of the defense, maximum longitudinal gap within the defensive unit and goal-side numerical advantage. The gap is a geometric measure, not an identified tactical defensive line.

Using leave-one-match-out validation, ridge regression models were evaluated. Encoding categorical variables and standardizing numerical variables were done on each training fold. Negative predictions were set to zero. Holding out entire matches prevents observations from the same match being used for both training and evaluation. Mean absolute error (MAE) was the primary performance measure, along with rank correlation and R². Other model versions, variations in data cleaning, feature elimination and match-level uncertainty using bootstrapping were also assessed.

## Results

| Out-of-sample metric | Baseline | Enhanced |
|---|---:|---:|
| MAE (metres; lower is better) | 13.681 | 13.275 |
| R² | 0.082 | 0.124 |
| High-progression turnovers identified among 116 reviewed | 43 | 52 |
| Review precision | 37.1% | 44.8% |

*Table 1. Held-out predictions; review precision is based on team-match-level rankings.*

Positional variables decreased the MAE by 0.406 meters, a 2.97% improvement overall, with improved performance on 14 of the 20 matches. Match-cluster bootstrapping of held-out predictions estimated a 95% interval of 0.72% to 5.49% for relative MAE improvement. Random forest and polynomial ridge models produced similar decreases in MAE. The enhanced model’s MAE increased by 0.19 meters when goal-side defender count was removed, the largest increase among the feature ablations. Although positional variables appear to be important, the explained variance remains small.

The enhanced classification model improved performance on final-third entries, with ROC-AUC increasing by 0.039. The confidence interval for the improvement in penalty-area entry discrimination still contained zero.

## From prediction to practice

Based on the held-out predictions, turnovers in each team-match were ordered and the top 20% (rounded up) were extracted. This yielded 116 turnovers across 40 team-match samples. Compared with the 116 highest actual progressions, the enhanced model identified 52 turnovers, as opposed to 43 for the baseline model. Review precision improved by 7.8 percentage points. The intent was to identify turnovers with the highest potential for progression rather than criticize a particular tactical strategy used to counteract counterattacks.

The model correctly identified examples of high and low progression but also made errors. It estimated progression of 33.9 m when the ball moved only 2.6 m. In another high-progression event, the model estimated 11.9 m when the ball actually moved 38.1 m. In this event, 10 goal-side outfield players failed to stop the advance. When assessing instances like this, tactically oriented qualitative analysis should complement score interpretation.

![Four tactical turnover case studies from held-out matches.](figures/tactical_case_studies.png)

*Figure 1. Four held-out examples with the team losing ball possession in blue and the gaining team in red. Yellow trajectories represent ball movement. Predicted and actual progression are measured in meters.*

## Limitations and implications

Due to the small sample size and insufficient tracking data, the generalizability of results is limited. Extrapolating player positions is prone to error. Removing records further decreases sample size and may introduce selection bias. Bootstrapping estimates uncertainty across the observed matches without establishing generalizability. Some contextual data can only be gained when possession changes, thus this study cannot be used to make live pre-turnover predictions. It estimates vulnerability conditional on a turnover, not the causal effect of positioning.

This study describes a method of evaluating defense within a match to use as feedback for coaching; however, further research in other leagues, taking into account player speed and opponent pressure, would be beneficial to creating a more versatile methodology.

## Reproduction and data

The public data can be acquired on its own from [SkillCorner Open Data](https://github.com/SkillCorner/opendata). For reproduction, follow the steps in [REPRODUCE.md](REPRODUCE.md). The source dataset is not redistributed here. A clean-environment run reproduced the prediction dataset and coaching-review results; see [REPRODUCTION_RESULTS.md](REPRODUCTION_RESULTS.md).

I used AI in code development, debugging and writing this manuscript.
