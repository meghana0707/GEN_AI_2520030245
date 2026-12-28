import pandas as pd

from evalkit import LABELS


# ---------------------------------------------------
# 1. Load Generated Results
# ---------------------------------------------------

df = pd.read_csv(
    "sweep_raw.csv",
    encoding="utf-8-sig"
)

df["reviewed_label"] = (
    df["reviewed_label"]
    .fillna("")
    .astype(str)
    .str.strip()
)


# ---------------------------------------------------
# 2. Assign Final Labels
# ---------------------------------------------------

df["final"] = df["reviewed_label"].where(
    df["reviewed_label"] != "",
    df["label"]
)


# ---------------------------------------------------
# 3. Calculate Reviewer Agreement
# ---------------------------------------------------

reviewed = df["reviewed_label"] != ""

if reviewed.any():

    agreement = (
        df.loc[reviewed, "final"] ==
        df.loc[reviewed, "label"]
    ).mean()

    changed = (
        df.loc[reviewed, "final"] !=
        df.loc[reviewed, "label"]
    ).sum()

    print("Reviewed answers:", reviewed.sum())

    print("Labels changed:", changed)

    print(f"Agreement: {agreement:.1%}")

else:

    print("No manual reviews yet.")
    print("Showing automatic labels.")


# ---------------------------------------------------
# 4. Display Final Evaluation
# ---------------------------------------------------

result = pd.crosstab(
    df["setting"],
    df["final"]
).reindex(
    columns=LABELS,
    fill_value=0
)

print("\nFinal Evaluation Results:\n")

print(result.to_string())