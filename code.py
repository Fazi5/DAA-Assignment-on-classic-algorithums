"""
Assignment 2 - Design & Analysis of Algorithms
Author: Muhammad Faizan Mahdi
Updated Version: With automatic sampling for long columns (>10,000 rows)
-----------------------------------------------------------
Implements Insertion Sort, Merge Sort, Bubble Sort (ascending & descending),
handles 'NA' missing values (median replacement), measures execution time,
and visualizes results using bar graphs.
"""

import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt
import sys
from typing import List, Dict, Tuple

# Ensure stdout uses UTF-8 where possible (avoids UnicodeEncodeError on Windows consoles)
try:
    # Python 3.7+ provides reconfigure for text streams
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    # If reconfigure isn't available or fails, ignore and continue; prints will fall back
    pass


# ============================================================
# 1) DATA PREPARATION
# ============================================================
def load_and_prepare_data(filepath: str) -> pd.DataFrame:
    """
    Load CSV, extract numeric columns, replace 'NA' and NaN values with column median.
    Returns numeric DataFrame.
    """
    df_raw = pd.read_csv(filepath, low_memory=False)
    df_numeric = pd.DataFrame()

    # Convert columns to numeric, keeping only numeric ones
    for col in df_raw.columns:
        converted = pd.to_numeric(df_raw[col], errors='coerce')
        if not converted.isna().all():
            df_numeric[col] = converted

    # Fill missing values with column median
    for col in df_numeric.columns:
        median = df_numeric[col].median(skipna=True)
        if np.isnan(median):
            df_numeric.drop(columns=[col], inplace=True)
        else:
            df_numeric[col] = df_numeric[col].fillna(median)

    return df_numeric.astype(float)


# ============================================================
# 2) SORTING ALGORITHMS
# ============================================================
def insertion_sort(arr: List[float], order: str = 'asc') -> List[float]:
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        if order == 'asc':
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
        else:
            while j >= 0 and a[j] < key:
                a[j + 1] = a[j]
                j -= 1
        a[j + 1] = key
    return a


def merge(left: List[float], right: List[float], order: str) -> List[float]:
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if order == 'asc':
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
        else:
            if left[i] >= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(arr: List[float], order: str = 'asc') -> List[float]:
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], order)
    right = merge_sort(arr[mid:], order)
    return merge(left, right, order)


def bubble_sort(arr: List[float], order: str = 'asc') -> List[float]:
    a = arr[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if order == 'asc':
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
            else:
                if a[j] < a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
        if not swapped:
            break
    return a


# ============================================================
# 3) PERFORMANCE MEASUREMENT
# ============================================================
def time_sort_function(func, arr: List[float], order: str = 'asc') -> Tuple[float, List[float]]:
    """Measure processor time for a given sort function."""
    arr_copy = arr[:]
    start = time.process_time()
    sorted_arr = func(arr_copy, order)
    end = time.process_time()
    return end - start, sorted_arr


def measure_performance_for_dataframe(df: pd.DataFrame, sample_limit: int = 10000) -> Tuple[pd.DataFrame, Dict]:
    """
    Run Insertion, Merge, and Bubble Sort (asc & desc) for each numeric attribute.
    If a column has more than 'sample_limit' rows, sample it for Insertion & Bubble.
    """
    rows = []
    examples = {}

    for col in df.columns:
        col_data = df[col].tolist()
        n = len(col_data)

        # Decide if sampling is needed
        if n > sample_limit:
            sampled_data = list(np.random.choice(col_data, size=sample_limit, replace=False))
            # Use ASCII arrow substitute to avoid encoding issues on some consoles
            print(f"Column '{col}' has {n} rows -> using {sample_limit} sample values for Insertion & Bubble Sorts.")
        else:
            sampled_data = col_data[:]

        # Measure times
        # Merge Sort → always full data
        t_merge_asc, merge_asc = time_sort_function(merge_sort, col_data, 'asc')
        t_merge_desc, merge_desc = time_sort_function(merge_sort, col_data, 'desc')

        # Insertion & Bubble → use sampled subset if needed
        t_ins_asc, ins_asc = time_sort_function(insertion_sort, sampled_data, 'asc')
        t_ins_desc, ins_desc = time_sort_function(insertion_sort, sampled_data, 'desc')
        t_bub_asc, bub_asc = time_sort_function(bubble_sort, sampled_data, 'asc')
        t_bub_desc, bub_desc = time_sort_function(bubble_sort, sampled_data, 'desc')

        rows.append({
            "Attribute Name": col,
            "Insertion Sort (Non-Increasing/desc)": t_ins_desc,
            "Merge Sort (Non-Increasing/desc)": t_merge_desc,
            "Bubble Sort (Non-Increasing/desc)": t_bub_desc,
            "Insertion Sort (Non-Decreasing/asc)": t_ins_asc,
            "Merge Sort (Non-Decreasing/asc)": t_merge_asc,
            "Bubble Sort (Non-Decreasing/asc)": t_bub_asc
        })

        examples[col] = {
            "Insertion Asc (first 5)": ins_asc[:5],
            "Merge Asc (first 5)": merge_asc[:5],
            "Bubble Asc (first 5)": bub_asc[:5]
        }

    perf_df = pd.DataFrame(rows)
    return perf_df, examples


# ============================================================
# 4) VISUALIZATION
# ============================================================
def plot_performance_for_attribute(perf_df: pd.DataFrame, attribute: str):
    """Plot bar charts comparing times for one attribute."""
    row = perf_df[perf_df["Attribute Name"] == attribute]
    if row.empty:
        print(f"Attribute '{attribute}' not found in performance table.")
        return
    row = row.iloc[0]

    labels = ["Insertion", "Merge", "Bubble"]
    times_desc = [
        row["Insertion Sort (Non-Increasing/desc)"],
        row["Merge Sort (Non-Increasing/desc)"],
        row["Bubble Sort (Non-Increasing/desc)"]
    ]
    times_asc = [
        row["Insertion Sort (Non-Decreasing/asc)"],
        row["Merge Sort (Non-Decreasing/asc)"],
        row["Bubble Sort (Non-Decreasing/asc)"]
    ]

    plt.figure(figsize=(8, 4))
    plt.bar(labels, times_desc)
    plt.title(f"CPU Time (Non-Increasing Order) - {attribute}")
    plt.ylabel("CPU Time (s)")
    plt.show()

    plt.figure(figsize=(8, 4))
    plt.bar(labels, times_asc)
    plt.title(f"CPU Time (Non-Decreasing Order) - {attribute}")
    plt.ylabel("CPU Time (s)")
    plt.show()


def plot_summary_all_attributes(perf_df: pd.DataFrame):
    """Show average performance comparison across all attributes."""
    desc_cols = [
        "Insertion Sort (Non-Increasing/desc)",
        "Merge Sort (Non-Increasing/desc)",
        "Bubble Sort (Non-Increasing/desc)"
    ]
    asc_cols = [
        "Insertion Sort (Non-Decreasing/asc)",
        "Merge Sort (Non-Decreasing/asc)",
        "Bubble Sort (Non-Decreasing/asc)"
    ]
    mean_desc = perf_df[desc_cols].mean().values
    mean_asc = perf_df[asc_cols].mean().values
    labels = ["Insertion", "Merge", "Bubble"]

    plt.figure(figsize=(8, 6))
    plt.subplot(2, 1, 1)
    plt.bar(labels, mean_desc)
    plt.title("Mean CPU Time (Non-Increasing Order)")
    plt.ylabel("CPU Time (s)")

    plt.subplot(2, 1, 2)
    plt.bar(labels, mean_asc)
    plt.title("Mean CPU Time (Non-Decreasing Order)")
    plt.ylabel("CPU Time (s)")

    plt.tight_layout()
    plt.show()


# ============================================================
# 5) MAIN EXECUTION
# ============================================================
def main():
    filepath = "Dataset - Dataset.csv"
    print("\n===== Assignment 2: Sorting Algorithms Performance =====")

    print("\n[1] Loading and preparing data...")
    df = load_and_prepare_data(filepath)
    print(f"Loaded {len(df.columns)} numeric attributes and {len(df)} records.\n")

    print("[2] Measuring performance of Insertion, Merge, and Bubble Sorts...")
    perf_df, examples = measure_performance_for_dataframe(df, sample_limit=10000)
    perf_df.to_csv("performance_comparison_table.csv", index=False)
    print("Performance results saved to 'performance_comparison_table.csv'\n")

    print("[3] Performance Comparison Table (first few rows):")
    print(perf_df.head().to_string(index=False))

    # Plot for first attribute
    if not perf_df.empty:
        attribute = perf_df.iloc[0]["Attribute Name"]
        print(f"\n[4] Plotting performance for first attribute: {attribute}")
        plot_performance_for_attribute(perf_df, attribute)

    print("\n[5] Plotting summary across all attributes...")
    plot_summary_all_attributes(perf_df)

    print("\n[6] Example sorted output (first attribute):")
    first_attr = df.columns[0]
    print(examples[first_attr])

    print("\n===== Program Finished Successfully =====")


if __name__ == "__main__":
    main()
