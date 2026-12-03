
import pandas as pd
import numpy as np


def clean_agent_data(transactions, agents):

    df = transactions.copy()
    original_rows = len(df)

    cleaning_log = []

    # 1. Remove duplicate transactions
    duplicates = df["txn_id"].duplicated().sum()
    df = df.drop_duplicates(subset="txn_id", keep="first").copy()

    cleaning_log.append({
        "Cleaning Action": "Removed duplicate transactions",
        "Rows Affected": int(duplicates)
    })

    # 2. Standardise transaction types
    original_types = df["txn_type"].copy()

    df["txn_type"] = (
        df["txn_type"]
        .astype("string")
        .str.strip()
        .str.lower()
        .map({
            "deposit": "Deposit",
            "withdrawal": "Withdrawal"
        })
    )

    type_changes = (
        original_types.fillna("").astype(str).str.strip().str.lower()
        != df["txn_type"].fillna("").astype(str).str.lower()
    ).sum()

    cleaning_log.append({
        "Cleaning Action": "Standardised transaction types",
        "Rows Affected": int(type_changes)
    })

    # 3. Convert amounts to numeric values
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    # Identify missing or invalid amounts
    df["amount_imputed"] = df["amount"].isna()

    missing_amounts = int(df["amount_imputed"].sum())

    # Replace missing amounts with the median
    median_amount = df["amount"].median()

    if pd.isna(median_amount):
        raise ValueError("No valid transaction amounts available for imputation.")

    df["amount"] = df["amount"].fillna(median_amount)

    cleaning_log.append({
        "Cleaning Action": "Imputed missing or invalid amounts using median",
        "Rows Affected": missing_amounts
    })

    # 4. Standardise transaction dates
    df["txn_date"] = (
        df["txn_date"]
        .astype("string")
        .str.strip()
        .str.replace("/", "-", regex=False)
    )

    df["txn_date"] = pd.to_datetime(
        df["txn_date"],
        errors="coerce"
    )

    cleaning_log.append({
        "Cleaning Action": "Standardised transaction dates",
        "Rows Affected": int(df["txn_date"].isna().sum())
    })

    # 5. Detect outliers using the IQR method
    q1 = df["amount"].quantile(0.25)
    q3 = df["amount"].quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    df["is_outlier"] = (
        (df["amount"] < lower_bound) |
        (df["amount"] > upper_bound)
    )

    cleaning_log.append({
        "Cleaning Action": "Flagged transaction amount outliers using IQR",
        "Rows Affected": int(df["is_outlier"].sum())
    })

    # 6. Merge agent information
    df = df.merge(
        agents[["agent_id", "county"]],
        on="agent_id",
        how="left"
    )

    unknown_agents = int(df["county"].isna().sum())
    df["county"] = df["county"].fillna("Unknown")

    cleaning_log.append({
        "Cleaning Action": "Identified unknown agent records",
        "Rows Affected": unknown_agents
    })

    # 7. Record final row count
    cleaning_log.append({
        "Cleaning Action": "Final cleaned transaction records",
        "Rows Affected": len(df)
    })

    return df, pd.DataFrame(cleaning_log)
