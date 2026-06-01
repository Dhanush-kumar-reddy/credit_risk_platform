import pandas as pd


importance_df = pd.read_csv(
    "data/feature_importance.csv"
)

top_features = (
    importance_df
    .sort_values(
        "importance",
        ascending=False
    )
    .head(10)
)

rules = []

for i, row in enumerate(
    top_features.itertuples(),
    start=1
):

    rules.append(
        {
            "rule_id": i,
            "feature": row.feature,
            "rule":
            f"Monitor customers with unusual values in {row.feature}",
            "action": "Manual Review"
        }
    )

rules_df = pd.DataFrame(rules)

rules_df.to_csv(
    "data/business_rules.csv",
    index=False
)

print(rules_df)
print()
print("Rules Generated")