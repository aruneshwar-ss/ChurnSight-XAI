import pandas as pd

files = {
"Performance_Metrics":"model_performance_summary.csv",
"Baseline_Comparison":"final_baseline_comparison_table.csv",
"Ablation_Study":"ablation_overall_best.csv",
"Threshold_Optimization":"threshold_results.csv",
"Risk_Scoring":"risk_scoring_validation.csv",
"LIME_Stability":"lime_stability.csv",
"Search_Strategy":"search_strategy_comparison.csv",
"Test_Risk_Scores":"test_risk_scores.csv",
"Submission_Summary":"submission.csv"
}

with pd.ExcelWriter("Project_Results_Summary.xlsx") as writer:
    for sheet,file in files.items():
        pd.read_csv(file).to_excel(writer,sheet_name=sheet,index=False)

print("Workbook created.")