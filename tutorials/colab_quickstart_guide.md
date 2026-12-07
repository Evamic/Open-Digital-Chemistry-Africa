# Google Colab Quickstart Guide for Students and Lecturers

This guide explains how to run the `Open-Digital-Chemistry-Africa` notebooks on **Google Colab** using any standard web browser—even on an entry-level laptop or tablet without installing Python locally.

## 1. Prerequisites
- A free Google account.
- A modern web browser (Chrome, Edge, Firefox, or Brave).
- Intermittent or modest internet connectivity (notebooks only require network access during session startup, `pip install -q rdkit` in Modules 2 and 5, and saving).

## 2. Opening a Notebook
1. Navigate to [https://colab.research.google.com/](https://colab.research.google.com/).
2. Choose **Upload** (to load a `.ipynb` file downloaded from the repository) or **GitHub** (once your instructor shares the published repository URL).
3. Click **Connect** in the top-right corner to allocate a free CPU runtime.

## 3. Running Cells Safely
- Click the **Play** button on the left of each code cell (or press `Shift + Enter`) in top-to-bottom order.
- Do not skip the **Environment Setup** cell at the top of each notebook—it verifies package versions and loads or prepares datasets automatically.
- In Modules 2 and 5, `!pip install -q rdkit` takes roughly 15–30 seconds on a standard Colab CPU instance.

## 4. Low-Bandwidth and Offline Tips for Nigerian / SSA Campuses
- **Pre-cache packages in a workshop lab:** If campus Wi-Fi is congested during a class of 50 students, run the notebooks locally via a shared USB installer containing Python 3.12 + wheelhouse (`pip download -r requirements.txt -d wheels/`).
- **Save your work:** Select `File -> Save a copy in Drive` so your completed exercises persist across Colab timeouts (Colab free runtimes reset temporary files after inactivity).
- **Export outputs:** Download generated `.csv` and `.png` files from the left-hand **Files** sidebar (`outputs/`) before closing the tab.
