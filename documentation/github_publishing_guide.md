# Publishing `Open-Digital-Chemistry-Africa` to GitHub and Zenodo

> **Note:** This repository has been prepared locally as a complete open-source package. No public GitHub URL is claimed until you complete the publishing steps below.

## Step 1: Create the GitHub Repository
1. Sign in to GitHub and create a new public repository named `Open-Digital-Chemistry-Africa` (do **not** initialise with a second README or licence, as they already exist locally).
2. Copy the repository HTTPS or SSH remote URL (e.g., `https://github.com/<your-username>/Open-Digital-Chemistry-Africa.git`).

## Step 2: Initialise Git and Push Locally Prepared Files
Run the following commands from inside `Open-Digital-Chemistry-Africa/`:

```bash
git init
git branch -M main
git add .
git commit -m "Initial release: Open Digital Chemistry Africa v1.0.0"
git remote add origin https://github.com/<your-username>/Open-Digital-Chemistry-Africa.git
git push -u origin main
```

## Step 3: Update Placeholder URLs and Add Google Colab Badges
Once pushed, replace `<your-username>` in `CITATION.cff` and add direct Colab launch badges to `README.md` using the pattern:

```markdown
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<your-username>/Open-Digital-Chemistry-Africa/blob/main/notebooks/01_Python_for_Chemists.ipynb)
```

## Step 4: Mint a Permanent Archival DOI via Zenodo
1. Log in to [https://zenodo.org/](https://zenodo.org/) using your GitHub account.
2. Under **GitHub** settings in Zenodo, toggle `Open-Digital-Chemistry-Africa` to **ON**.
3. Create a GitHub release tag `v1.0.0` (`Releases -> Draft a new release`).
4. Zenodo will automatically archive the release snapshot and issue a persistent DOI (which can then be added to `CITATION.cff` and the manuscript's Software Availability section).
