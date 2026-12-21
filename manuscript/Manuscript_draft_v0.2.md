# Workplace discrimination and functional health outcomes among employed U.S. adults: cross-sectional findings from the 2018 and 2022 General Social Survey

> DRAFT v0.2 — internal candidate draft, 2026-12-21 (adds Figure 3 and events in Table 4; v0.1 preserved). Exploratory repeated cross-sectional analysis, not causal. Author, funding, ethics, conflicts, CRediT and AI-use statements to be finalised at submission.

## Abstract

Workplace discrimination is a common adverse exposure, but associations with functional health outcomes across different forms of discrimination remain unclear. Using the 2018 (n = 1,446) and 2022 (n = 2,036) General Social Survey samples of employed U.S. adults, we examined past-12-month workplace discrimination because of race/ethnicity, gender and age in relation to any sickness absence and any poor mental health days in the past 30 days, using survey weights and Taylor-linearized variance estimation. Weighted prevalence was 5.36% and 4.33% for race/ethnicity discrimination, 5.06% and 6.11% for gender discrimination, and 7.27% and 8.52% for age discrimination. In models adjusted for sociodemographic and health characteristics, gender discrimination was associated with poor mental health days in 2018 (OR 2.29, 95% CI 1.06–4.94) and in 2022 (2.11, 0.99–4.48); age discrimination was associated in 2018 (2.07, 1.22–3.51) but not in 2022 (1.29, 0.62–2.69); race/ethnicity discrimination was not associated. Associations with sickness absence were weaker and inconsistent. Findings are descriptive and cross-sectional.

**Key words:** Workplace discrimination, Gender, Age, Mental health, Sickness absence, General Social Survey

## INTRODUCTION

Workplace discrimination is a psychosocial hazard that affects large groups of workers and has been associated with poorer mental and physical health, lower wellbeing and reduced work functioning [1]. A meta-analytic review of perceived discrimination reported consistent associations with poorer mental health and a range of health behaviours, and emphasised that discrimination operates across multiple statuses including race/ethnicity, gender and age [1]. In the workplace, discrimination is often considered alongside harassment and other forms of mistreatment; analyses of the U.S. General Social Survey (GSS) have shown that perceptions of workplace mistreatment contribute to gendered health inequalities and that discrimination and harassment are experienced differently by women and men [2]. Cohort evidence from working populations also links workplace harassment to poorer health [4].

Specific forms of workplace discrimination differ in how openly they are expressed, how often they are reported and which groups are exposed. Age discrimination has been linked to lower psychological wellbeing and job-related outcomes among older workers [3], while gender discrimination has been associated with distress, health complaints and work withdrawal [2,4]. Race/ethnicity discrimination is less frequently reported in general population surveys but has been associated with worse health in meta-analytic and cohort studies [1,4]. Much of this work either pools different forms of mistreatment into a single measure, focuses on one status at a time, or uses earlier survey waves. Studies that examine separate forms of discrimination with functional outcomes relevant to employers and occupational health services are fewer.

Functional outcomes such as sickness absence and days of poor mental health translate workplace exposure into observable work loss and health burden. In occupational health research, sick leave due to mental disorders is associated with longer absence and return-to-work difficulties [6], and psychosocial working conditions and inequality in working conditions have been linked to health outcomes in national and organisational samples [5,7]. Understanding whether different forms of discrimination relate to these outcomes can inform occupational health surveillance, workplace prevention programmes and the design of support for affected workers.

The 2018 and 2022 GSS [8,9] both fielded a Quality of Working Life (QWL) module that asks employed respondents about discrimination at work because of race or ethnicity, gender and age, together with questions on recent sickness absence and poor mental health days. The 2022 survey also changed its data collection mode, including a web component, which may affect self-reported sensitive experiences. Using these two waves, we examined the associations of three separate forms of workplace discrimination with any sickness absence and any poor mental health days among employed U.S. adults, and compared patterns across waves. The analysis is exploratory and repeated cross-sectional, and is intended to describe associations rather than to estimate causal effects.

## SUBJECTS AND METHODS

### Data sources and samples

We used the public-use 2018 and 2022 General Social Survey files [8,9] obtained from the GSS Data Explorer. The GSS is a nationally representative household survey of U.S. adults; the 2018 and 2022 waves included QWL modules administered to employed respondents. Analyses for each wave used respondents who were employed at the time of the survey (work status categories 1–3) and who had a valid 2018/2022 cross-sectional weight (`wtssnrps`), giving 1,446 respondents in 2018 and 2,036 in 2022. For a sensitivity analysis, we used the 2022 combined sample with the AmeriSpeak oversample weight (`wtssps_as`, n = 2,444 employed weight-valid respondents). The weights are documented in GSS Methodological Reports #137 and #138 [10,11].

### Exposures and outcomes

Exposures were past-12-month workplace discrimination because of race or ethnicity (`wkracism`; item wording: "Do you feel in any way discriminated against on your job because of your race or ethnic origin?"), gender (`wksexism`; "Do you feel in any way discriminated against on your job because of your gender?"), and age (`wkageism`; "Do you feel in any way discriminated against on your job because of your age?"). Responses were coded 1 for yes and 2 for no, with don't know, no answer, not applicable and skipped-on-web treated as missing. The three items were fielded in both 2018 and 2022.

Primary outcomes were any sickness absence in the past 30 days (`misswork` > 0) and any days of poor mental health in the past 30 days (`mntlhlth` > 0), using values within 0–30 days. We also present weighted prevalence of each outcome by exposure group.

### Covariates

Covariates were age (18–89 years), sex (female vs male), race/ethnicity (non-Hispanic White reference; non-Hispanic Black, Hispanic, non-Hispanic other), education (0–4), usual weekly hours (1–89), self-employment, poor self-rated health and past-12-month depression. Self-rated health and depression are contemporaneous with the exposures and outcomes and may lie on the pathway; models including them are descriptive adjustments rather than causal controls.

### Statistical analysis

We used the official survey design variables `vstrat` (strata) and `vpsu` (primary sampling units) and Taylor-linearized variance estimation. Logistic regression models were: crude (exposure alone); Model 1, adjusted for age, sex, race/ethnicity and education; and Model 2, Model 1 plus weekly hours, self-employment, poor self-rated health and past-12-month depression. Model 2 is the primary reported model; the crude model and Model 1 are reported for comparison. When covariate missingness reduced the analytic sample, variance estimation used domain analysis, retaining all sampling rows with non-domain scores set to zero, to avoid lonely PSUs.

Sensitivity analyses compared Model 2 with a Model 2-lite that excluded self-rated health, which was missing for a ballot-dependent portion of the 2018 sample, and repeated key models in the 2022 combined sample with `wtssps_as`. We also tested sex-by-discrimination product terms in exploratory models; interaction tests were not corrected for multiple comparisons and are reported for hypothesis generation only. All tests were two-sided. Analyses used Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1, SciPy 1.18.1 and statsmodels 0.15.0. Logistic models were fitted as binomial generalized linear models with the survey weight applied as an observation-level variance weight; standard errors were obtained from a custom Taylor-linearized sandwich estimator using `vstrat` and `vpsu`. The GSS uses de-identified public-use data; this secondary analysis required no additional ethics approval or informed consent.

## RESULTS

### Sample characteristics and exposure prevalence

Analytic samples comprised 1,446 employed respondents in 2018 and 2,036 in the 2022 baseline sample (2,444 in the 2022 combined sample). Weighted prevalence of past-12-month workplace discrimination in 2018 was 5.36% for race/ethnicity (80 of 1,410), 5.06% for gender (95 of 1,410) and 7.27% for age (125 of 1,412); in 2022 the corresponding figures were 4.33% (105 of 1,950), 6.11% (137 of 1,948) and 8.52% (155 of 1,954) (Table 1).

Weighted prevalence of any sickness absence in the past 30 days was 17.92% in 2018 and 19.80% in 2022, and of any poor mental health days 44.29% and 47.64%, respectively. For poor mental health days, prevalence was higher among respondents reporting gender discrimination (67.42% vs 42.97% in 2018; 79.03% vs 45.69% in 2022) and age discrimination (68.41% vs 42.39%; 62.10% vs 46.25%) than among those not reporting it; differences for race/ethnicity discrimination were smaller and inconsistent (35.80% vs 44.76%; 51.61% vs 47.37%). Patterns for sickness absence were less consistent (Table 1).

### Workplace discrimination and poor mental health days

In models adjusted for sociodemographic and health characteristics (Model 2), gender discrimination was associated with any poor mental health days in 2018 (OR 2.29, 95% CI 1.06–4.94; n = 890) and the estimate was similar in 2022 (2.11, 0.99–4.48; n = 1,691; p = 0.053) (Table 2). Age discrimination was associated with poor mental health days in 2018 (2.07, 1.22–3.51; n = 891) but not in 2022 (1.29, 0.62–2.69; n = 1,693). Race/ethnicity discrimination was not associated with poor mental health days in either wave (2018: 0.83, 0.45–1.55; 2022: 1.02, 0.55–1.90). Crude and Model 1 estimates were larger than Model 2 estimates for gender and age discrimination, reflecting attenuation after adjustment for self-rated health and depression.

### Workplace discrimination and sickness absence

Associations with sickness absence were weaker and inconsistent (Table 3). In 2018, age discrimination was associated with any sickness absence in Model 2 (2.57, 1.39–4.77; n = 896), whereas gender discrimination (1.63, 0.82–3.23) and race/ethnicity discrimination (1.72, 0.67–4.40) were not. In 2022, none of the three forms was associated with sickness absence in Model 2 (race/ethnicity 1.38, 0.62–3.08; gender 1.32, 0.74–2.37; age 1.15, 0.65–2.06). The age discrimination estimate in 2018 remained significant in the crude (2.37, 1.33–4.23) and Model 1 (2.24, 1.25–4.02) models.

### Sensitivity analyses

In the Model 2-lite analysis excluding self-rated health, estimates for poor mental health days were 2.31 (1.18–4.49; n = 1,344) for gender discrimination and 2.43 (1.51–3.92; n = 1,346) for age discrimination in 2018, and 2.06 (0.97–4.40; n = 1,691) and 1.29 (0.61–2.70; n = 1,693) in 2022; race/ethnicity estimates remained close to the null (0.82 and 1.02). In the 2022 combined sample (`wtssps_as`), Model 2 estimates were 1.90 (0.96–3.74) for gender discrimination and 1.12 (0.52–2.40) for age discrimination in relation to poor mental health days, and 1.44 (0.86–2.43) and 1.22 (0.69–2.15) for sickness absence. Exploratory sex-by-discrimination interactions were not statistically significant in either wave (Table 4).

## DISCUSSION

In two waves of the General Social Survey, we found that gender and age discrimination at work were associated with poor mental health days among employed U.S. adults, with larger and more consistent estimates in 2018 than in 2022. Race/ethnicity discrimination was not associated with either outcome, although the exposed groups were small and estimates imprecise. Sickness absence showed an association with age discrimination in 2018 only; other associations with absence were weak or inconsistent. Estimates for gender and age discrimination were attenuated after adjustment for self-rated health and depression, which are contemporaneous with the exposures and outcomes and may lie on the pathway.

The pattern for gender discrimination is consistent with prior analyses of workplace mistreatment and gendered health inequalities, which reported that perceptions of discrimination and harassment contribute to differences in self-reported health [2]. It also aligns with work linking workplace age discrimination to psychological wellbeing [3] and with reviews of perceived discrimination and health [1]. By separating three forms of discrimination, our analysis suggests that the associations are not uniform across statuses: gender and age discrimination showed clearer associations with mental health days, whereas race/ethnicity discrimination did not. The small number of respondents reporting race/ethnicity discrimination (79–100 exposed respondents per wave; 35–51 events for poor mental health days) limits the precision of these estimates, and the confidence intervals include modest positive associations in 2022. The results therefore do not indicate an absence of association for race/ethnicity discrimination.

The weaker associations with sickness absence are consistent with the multifactorial nature of absenteeism, which reflects job characteristics, employer policies, health care access and reporting practices as well as psychological distress. In occupational health research, sickness absence due to mental disorders is associated with longer absence and complex return-to-work trajectories, and workplace psychosocial conditions and inequality in working conditions are related to health outcomes across populations [5-7]. Our findings suggest that discrimination may be more closely related to self-reported mental health burden than to recent absence from work, although the cross-sectional design and the short 30-day recall window for absence preclude conclusions about direction or timing.

The difference between the 2018 and 2022 results for age discrimination should be interpreted in light of changes in the GSS sample design and mode of data collection between waves, as well as the small number of events in each wave. In 2022 the GSS included a web component alongside in-person interviews, which may influence reporting of sensitive experiences such as discrimination and of mental health days. The 2022 estimates for gender discrimination remained similar in magnitude to 2018 but had wider confidence intervals, and the combined-sample sensitivity analysis moved the estimate towards the null. These patterns are compatible with a combination of sampling variability, mode effects and genuine change; they do not support a conclusion that the association disappeared after 2022.

Strengths of this analysis include the use of two nationally representative GSS waves with a dedicated QWL module, separate items for three forms of workplace discrimination, the use of official survey weights and design variables with Taylor-linearized variance estimation, and sensitivity analyses for missing self-rated health and for the 2022 combined sample. Limitations include the cross-sectional design, which cannot establish temporal order between discrimination, mental health and absence; self-reported exposures and outcomes; the small numbers of respondents reporting discrimination, especially race/ethnicity discrimination; the 30-day recall window for both outcomes; and differences in survey mode and sample composition between waves. The analyses are descriptive, multiple comparisons were not corrected, and the findings apply to employed adults in the U.S. household population.

## CONCLUSIONS

Among employed U.S. adults in the 2018 and 2022 General Social Survey, gender and age discrimination at work were associated with poor mental health days, while associations with sickness absence were weaker and inconsistent and race/ethnicity discrimination estimates were imprecise. Workplace discrimination is a plausible target for occupational health monitoring and prevention, and repeated cross-sectional data with larger exposed groups and longitudinal designs are needed to clarify how different forms of discrimination relate to work functioning over time.

## Tables

**Table 1.** Weighted prevalence of past-12-month workplace discrimination and past-30-day functional outcomes among employed respondents, GSS 2018 and 2022 baseline (`wtssnrps`).

| Measure | 2018 | 2022 baseline |
|---|---|---|
| Employed, weight-valid n | 1,446 | 2,036 |
| Race/ethnicity discrimination, n/N | 80/1,410 | 105/1,950 |
| Race/ethnicity discrimination, weighted % | 5.36 | 4.33 |
| Gender discrimination, n/N | 95/1,410 | 137/1,948 |
| Gender discrimination, weighted % | 5.06 | 6.11 |
| Age discrimination, n/N | 125/1,412 | 155/1,954 |
| Age discrimination, weighted % | 7.27 | 8.52 |
| Any sickness absence, weighted % | 17.92 | 19.80 |
| Any poor mental health days, weighted % | 44.29 | 47.64 |
| Poor mental health days, exposed vs unexposed, % (race/ethnicity discrimination) | 35.80 vs 44.76 | 51.61 vs 47.37 |
| Poor mental health days, exposed vs unexposed, % (gender discrimination) | 67.42 vs 42.97 | 79.03 vs 45.69 |
| Poor mental health days, exposed vs unexposed, % (age discrimination) | 68.41 vs 42.39 | 62.10 vs 46.25 |
| Sickness absence, exposed vs unexposed, % (race/ethnicity discrimination) | 22.15 vs 17.69 | 26.34 vs 19.34 |
| Sickness absence, exposed vs unexposed, % (gender discrimination) | 23.17 vs 17.54 | 32.12 vs 19.03 |
| Sickness absence, exposed vs unexposed, % (age discrimination) | 32.35 vs 16.78 | 26.16 vs 19.24 |

Note. Exposure prevalence (n/N) was calculated among employed respondents with non-missing exposure data. Outcome prevalence by exposure group was calculated among respondents with non-missing exposure and outcome; the analytic sample for a given outcome is therefore slightly smaller than the exposure denominator and differs by outcome.

**Table 2.** Survey-weighted logistic regression of past-12-month workplace discrimination with any poor mental health days in the past 30 days, GSS 2018 and 2022 baseline.

| Wave | Exposure | Crude OR (95% CI), n, events | Model 1 OR (95% CI), n, events | Model 2 OR (95% CI), n, events |
|---|---|---|---|---|
| 2018 | Race/ethnicity discrimination | 0.69 (0.40–1.17) (n = 1,401; events = 617) | 0.74 (0.44–1.23) (n = 1,395; events = 615) | 0.83 (0.45–1.55) (n = 891; events = 385) |
| 2018 | Gender discrimination | 2.75 (1.57–4.81) (n = 1,401; events = 616) | 2.39 (1.31–4.34) (n = 1,395; events = 614) | 2.29 (1.06–4.94) (n = 890; events = 384) |
| 2018 | Age discrimination | 2.94 (1.85–4.69) (n = 1,403; events = 618) | 2.62 (1.66–4.13) (n = 1,397; events = 616) | 2.07 (1.22–3.51) (n = 891; events = 385) |
| 2022 baseline | Race/ethnicity discrimination | 1.19 (0.65–2.16) (n = 1,889; events = 897) | 1.67 (0.86–3.24) (n = 1,803; events = 866) | 1.02 (0.55–1.90) (n = 1,692; events = 800) |
| 2022 baseline | Gender discrimination | 4.48 (2.55–7.88) (n = 1,888; events = 896) | 2.91 (1.57–5.37) (n = 1,802; events = 865) | 2.11 (0.99–4.48) (n = 1,691; events = 800) |
| 2022 baseline | Age discrimination | 1.90 (1.03–3.53) (n = 1,891; events = 895) | 1.73 (0.89–3.35) (n = 1,804; events = 864) | 1.29 (0.62–2.69) (n = 1,693; events = 799) |

Note. Model 1 adjusts for age, sex, race/ethnicity and education; Model 2 adds weekly hours, self-employment, poor self-rated health and past-12-month depression. Domain analysis used for variance estimation when covariates were missing.

**Table 3.** Survey-weighted logistic regression of past-12-month workplace discrimination with any sickness absence in the past 30 days, GSS 2018 and 2022 baseline.

| Wave | Exposure | Crude OR (95% CI), n, events | Model 1 OR (95% CI), n, events | Model 2 OR (95% CI), n, events |
|---|---|---|---|---|
| 2018 | Race/ethnicity discrimination | 1.32 (0.68–2.57) (n = 1,407; events = 260) | 1.32 (0.69–2.54) (n = 1,402; events = 260) | 1.72 (0.67–4.40) (n = 896; events = 164) |
| 2018 | Gender discrimination | 1.42 (0.81–2.47) (n = 1,407; events = 258) | 1.37 (0.78–2.40) (n = 1,402; events = 258) | 1.63 (0.82–3.23) (n = 895; events = 163) |
| 2018 | Age discrimination | 2.37 (1.33–4.23) (n = 1,409; events = 260) | 2.24 (1.25–4.02) (n = 1,404; events = 260) | 2.57 (1.39–4.77) (n = 896; events = 164) |
| 2022 baseline | Race/ethnicity discrimination | 1.49 (0.75–2.96) (n = 1,913; events = 374) | 1.59 (0.77–3.27) (n = 1,824; events = 362) | 1.38 (0.62–3.08) (n = 1,717; events = 319) |
| 2022 baseline | Gender discrimination | 2.01 (1.16–3.50) (n = 1,911; events = 372) | 1.51 (0.85–2.70) (n = 1,822; events = 360) | 1.32 (0.74–2.37) (n = 1,716; events = 318) |
| 2022 baseline | Age discrimination | 1.49 (0.89–2.48) (n = 1,917; events = 374) | 1.35 (0.83–2.19) (n = 1,827; events = 362) | 1.15 (0.65–2.06) (n = 1,719; events = 319) |

Note. Model 1 adjusts for age, sex, race/ethnicity and education; Model 2 adds weekly hours, self-employment, poor self-rated health and past-12-month depression. Domain analysis used for variance estimation when covariates were missing.

**Table 4.** Sensitivity analyses: Model 2-lite (excluding self-rated health) and 2022 combined sample (`wtssps_as`). Cell entries are OR (95% CI) [n; events].

| Analysis | Exposure | Poor mental health days | Sickness absence |
|---|---|---|---|
| 2018 Model 2-lite | Race/ethnicity discrimination | 0.82 (0.47–1.43) [1,344; 591] | 1.66 (0.86–3.18) [1,350; 239] |
| 2018 Model 2-lite | Gender discrimination | 2.31 (1.18–4.49) [1,344; 590] | 1.34 (0.74–2.41) [1,350; 237] |
| 2018 Model 2-lite | Age discrimination | 2.43 (1.51–3.92) [1,346; 592] | 2.02 (1.12–3.64) [1,352; 239] |
| 2022 Model 2-lite | Race/ethnicity discrimination | 1.02 (0.55–1.90) [1,692; 800] | 1.37 (0.61–3.09) [1,717; 319] |
| 2022 Model 2-lite | Gender discrimination | 2.06 (0.97–4.40) [1,691; 800] | 1.29 (0.73–2.31) [1,716; 318] |
| 2022 Model 2-lite | Age discrimination | 1.29 (0.61–2.70) [1,693; 799] | 1.14 (0.63–2.05) [1,719; 319] |
| 2022 combined (`wtssps_as`) Model 2 | Race/ethnicity discrimination | 1.12 (0.63–2.00) [2,019; 944] | 1.48 (0.74–2.95) [2,049; 388] |
| 2022 combined (`wtssps_as`) Model 2 | Gender discrimination | 1.90 (0.96–3.74) [2,018; 944] | 1.44 (0.86–2.43) [2,048; 387] |
| 2022 combined (`wtssps_as`) Model 2 | Age discrimination | 1.12 (0.52–2.40) [2,018; 943] | 1.22 (0.69–2.15) [2,049; 388] |

Note. Model 2-lite adjusts for age, sex, race/ethnicity, education, weekly hours, self-employment and past-12-month depression. The 2022 combined sample uses `wtssps_as` (n = 2,444 employed weight-valid). Domain analysis used for variance estimation.

## Figures

**Figure 1.** Analytic sample flow for the 2018 and 2022 General Social Survey analyses. Boxes show employed respondents with valid analysis weights (`wtssnrps`), non-missing past-12-month discrimination items and past-30-day outcome items, and the Model 2 complete-case sample. The 2022 combined sample (`wtssps_as`, n = 2,444) is shown for the sensitivity analysis only. Counts are unweighted.

**Figure 2.** Model 2 odds ratios (95% confidence intervals) for the associations of past-12-month workplace discrimination because of race/ethnicity, gender and age with any poor mental health days, GSS 2018 and 2022 baseline samples. Model 2 adjusts for age, sex, race/ethnicity, education, weekly hours, self-employment, self-rated health and past-12-month depression. Odds ratios are plotted on a log scale; the dashed line marks OR = 1.0.

**Figure 3.** Model 2 odds ratios (95% confidence intervals) for the associations of past-12-month workplace discrimination because of race/ethnicity, gender and age with any sickness absence, GSS 2018 and 2022 baseline samples. Model 2 adjusts for age, sex, race/ethnicity, education, weekly hours, self-employment, self-rated health and past-12-month depression. Odds ratios are plotted on a log scale; the dashed line marks OR = 1.0.

## References

1. Pascoe EA, Smart Richman L (2009) Perceived discrimination and health: a meta-analytic review. Psychol Bull **135**, 531–54.
2. Harnois CE, Bastos JL (2018) Discrimination, harassment, and gendered health inequalities: do perceptions of workplace mistreatment contribute to the gender gap in self-reported health? J Health Soc Behav **59**, 283–99.
3. Roscigno VJ, Zheng H, Crowley M (2022) Workplace age discrimination and social-psychological well-being. Soc Ment Health **12**, 195–214.
4. Gale S, Mordukhovich I, Newlan S, McNeely E (2019) The impact of workplace harassment on health in a working cohort. Front Psychol **10**, 1181.
5. Ishida H (2013) Inequality in workplace conditions and health outcomes. Ind Health **51**, 501–13.
6. Muramatsu K, Fujino Y, Kubo T, Otani M, Matsuda S (2019) Relationship between treatment and period of absence among employees on sick leave due to mental disease. Ind Health **57**, 79–83.
7. Sasaki N, Kuroda R, Tsuno K, Imamura K, Eguchi H, Shimazu A, Kawakami N (2024) Loneliness without distress, chosen isolation (solitude) at the workplace, and mental health and job performance: a cross-sectional study of Japanese employees. Ind Health **62**, 265–70.
8. General Social Survey (2018) GSS 2018 [data set]. NORC at the University of Chicago. https://gss.norc.org. Accessed December 18, 2026.
9. General Social Survey (2022) GSS 2022 [data set]. NORC at the University of Chicago. https://gss.norc.org. Accessed December 18, 2026.
10. Wells BM, Seeskin ZH, Ihde A (2024) Post-stratification weights for GSS 1972–2022. GSS Methodological Report #137. NORC at the University of Chicago, Chicago.
11. Wells BM, Sparkman R (2024) GSS 2022 AmeriSpeak oversample. GSS Methodological Report #138 (preliminary). NORC at the University of Chicago, Chicago.
