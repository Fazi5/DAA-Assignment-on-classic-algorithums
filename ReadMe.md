# 📊 – Design & Analysis of Algorithms

**Author:** Muhammad Faizan Mahdi
**Course:** Design & Analysis of Algorithms

This project implements and compares classic sorting algorithms on real-world dataset columns. It focuses on **performance analysis**, **handling missing values**, and **visual comparison of execution time** for both ascending and descending orders.

---

## 🚀 Overview

The program:

* Loads a CSV dataset
* Extracts **numeric columns only**
* Handles missing values (`NA` / `NaN`) using **median replacement**
* Applies three sorting algorithms:

  * Insertion Sort
  * Merge Sort
  * Bubble Sort
* Measures **CPU execution time**
* Automatically **samples large datasets** to keep execution practical
* Generates **comparison tables and bar charts**

---

## 🧠 Algorithms Implemented

| Algorithm      | Order Supported        | Notes                        |
| -------------- | ---------------------- | ---------------------------- |
| Insertion Sort | Ascending & Descending | Efficient for small datasets |
| Merge Sort     | Ascending & Descending | Efficient for large datasets |
| Bubble Sort    | Ascending & Descending | Simple but slow              |

---

## ⚙️ Key Features

### ✅ Automatic Data Cleaning

* Converts columns to numeric
* Drops non-numeric columns
* Replaces missing values with the **median**

### ✅ Smart Sampling

* For columns with **more than 10,000 rows**:

  * Insertion Sort and Bubble Sort run on a random sample
  * Merge Sort always runs on the full dataset
* Prevents excessive execution time and crashes

### ✅ Performance Measurement

* Uses `time.process_time()` for accurate CPU timing
* Measures both:

  * **Non-Decreasing (Ascending)**
  * **Non-Increasing (Descending)**

### ✅ Visualization

* Bar charts for:

  * Individual attributes
  * Average performance across all attributes

---

## 📁 Project Structure

```
.
├── Dataset - Dataset.csv
├── performance_comparison_table.csv
├── main.py
└── README.md
```

---

## 🧪 Output Files

### 📄 `performance_comparison_table.csv`

Contains execution time (in seconds) for:

* Each sorting algorithm
* Each attribute
* Both ascending and descending orders

### 📊 Graphs

* Bar charts comparing sorting algorithms
* Summary plots showing mean execution times

---

## 🖥️ How to Run the Program

### 1️⃣ Install Required Libraries

Make sure Python 3.7+ is installed, then run:

```bash
pip install pandas numpy matplotlib
```

### 2️⃣ Place Dataset

Ensure your CSV file is named:

```
Dataset - Dataset.csv
```

and placed in the same directory as the script.

### 3️⃣ Run the Program

```bash
python main.py
```

---

## 📌 Sample Console Output

* Dataset loading status
* Sampling warnings for large columns
* Performance table preview
* Sorted output examples
* Graphs displayed automatically

---

## 📈 Why This Matters

This project demonstrates:

* Practical application of **time complexity concepts**
* Real-world data handling
* Performance trade-offs between sorting algorithms
* Visualization for clearer algorithm comparison



