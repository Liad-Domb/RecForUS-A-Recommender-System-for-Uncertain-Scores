# RecForUS — Interactive Demo System for Rank-Based Recommender Systems with Uncertain Scores

An interactive, web-based demo system that brings to life the **RankDist** algorithm — a novel probabilistic ranking framework for top-*K* recommendation under uncertainty. Users engage with the system by classifying their musical preferences, receiving personalized song recommendations, and competing against the algorithm to see whether human intuition or data-driven ranking produces better results.

> **Published & Presented at VLDB 2025**
> This project was accepted to the [VLDB (Very Large Data Bases)](https://www.vldb.org/) conference and presented as a live demonstration. The accompanying research paper is publicly available:
>
> [A Rank-Based Approach to Recommender System's Top-K Queries with Uncertain Scores](https://www.vldb.org/pvldb/vol18/p5267-gal.pdf)
> *Proceedings of the VLDB Endowment, Vol. 18*

---

## Table of Contents

- [Background](#background)
- [How the Demo Works](#how-the-demo-works)
- [Data Research](#data-research)
  - [Dataset Selection](#dataset-selection)
  - [Persona Modeling](#persona-modeling)
  - [User Classification](#user-classification)
  - [Distribution Model & Algorithm Evaluation](#distribution-model--algorithm-evaluation)
  - [Human Validation Study](#human-validation-study)
- [System Architecture & Technologies](#system-architecture--technologies)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [References](#references)
- [Team & Acknowledgements](#team--acknowledgements)

---

## Background

Most recommender systems rely on deterministic scores and assume user preferences can be captured with certainty. In practice, real-world feedback is noisy, incomplete, and ambiguous. The RankDist algorithm, introduced by Coral Scharf under the supervision of Prof. Avi Gal at the Technion — Israel Institute of Technology, addresses this gap by computing the *probability* that an item appears at a specific rank across many possible worlds, enabling top-*K* recommendations that are robust to uncertain scores.

Our project translates this theoretical framework into a hands-on, gamified experience grounded in real music data. The demo was specifically designed for live presentation at the VLDB conference, where attendees could scan a QR code, interact with the system on their phones, and gain intuitive insight into how uncertainty-aware ranking works.

---

## How the Demo Works

The demo guides users through a multi-stage experience:

1. **Song Rating** — Listen to 10 songs and indicate like/dislike for each. This builds a profile of the user's musical taste.
2. **Persona Classification** — Based on the ratings, the system assigns the user to one of five musical personas (David, Sophia, Emma, Thomas, or Olivia), each representing a distinct cluster of listening behavior.
3. **Getting to Know the Persona** — The user listens to songs their assigned persona enjoys, building familiarity with that persona's taste.
4. **Recommendation Challenge** — The user picks one of three recommendation tasks and selects the top 3 songs they would recommend to the persona from a list of 5:
  - **Relevant Set** — Choose the best 3 songs (order doesn't matter).
  - **Ordered List** — Rank the best 3 songs from first to third.
  - **Perfect Precision** — Select the exact correct top 3 (binary pass/fail).
5. **Results Comparison** — The user's picks are compared side-by-side against the RankDist algorithm's selections and the persona's true preferences, with a score revealing who recommended better.

---

## Data Research

A significant portion of this project involved rigorous data exploration, modeling, and validation to support the demo's interactive experience. The full research process is documented in the `Data Research/` folder, including detailed Jupyter notebooks.

### Dataset Selection

We initially explored the **Spotify Million Playlist Dataset**, but it lacked playcount information (critical for RankDist's personalized ranking) and Spotify's API rate limits caused significant data loss. We transitioned to two complementary datasets — **User Listening History** and **Music Info** — which together provide playcount data and rich audio features (danceability, energy, valence, tempo, etc.) without requiring external API calls.

### Persona Modeling

From over 6 million interaction records, we built user personas through:

- **Data filtering** — Genre-aware playcount thresholds, removal of low-activity users, and genre balance checks to create a high-quality subset of engaged listeners.
- **Feature aggregation** — Computing mean audio features per user across 11 dimensions.
- **PCA + KMeans clustering** — Reducing features to 2 principal components and clustering users into **5 distinct musical personas** (k=5), validated for stability across random seeds.
- **Centroid distance analysis** — Measuring how representative each user is within their cluster using Euclidean distance and percentile ranking.

### User Classification

To classify new users into personas in real time, we developed a lightweight weight-vector-based classification system. We explored multiple normalization strategies (relative, per-user, Z-score, min-max, global ratio) and validated them through two simulation frameworks:

- **Simple simulation** — Random preference assignment across 1,000 iterations to detect classification bias.
- **Smart simulation** — Genre-based preference probabilities reflecting realistic listener behavior.

The final approach uses **log-transformed min-max normalization** with a custom [0.5, 0.9] range, which proved most balanced and robust.

### Distribution Model & Algorithm Evaluation

To generate valid input for RankDist, we needed probability distributions over ranking labels for each track per cluster:

- **Label engineering** — Assigning discrete ranking labels (0–9) based on playcount percentiles.
- **Feature engineering** — Adding interaction features (PCA product, valence-energy product, centrality indicator) and creating three dataset variants per cluster (original, one-hot combined, one-hot only).
- **Model selection** — Evaluated YDF (Yggdrasil Decision Forests), NGBoost, LightGBM, TabNet, custom neural networks, and ALS matrix factorization. **YDF** was selected for its native tabular data support and ability to output full probability distributions across all rank classes.
- **Custom evaluation metrics** — Developed ordinal accuracy, weighted accuracy, and average weighted accuracy metrics to properly evaluate ranking predictions beyond simple exact-match accuracy.
- **Data reduction** — Filtered low-confidence predictions using cumulative top-5 probability thresholds, validated via t-SNE/PCA projections and correlation heatmaps.
- **Pre-computation** — 50 pre-computed 5-song sets per persona with algorithm results, ensuring sub-second response times during the live demo.

### Human Validation Study

We conducted a study with **37 participants** to validate the persona classification model. After interacting with the first two demo stages, participants answered three evaluation questions measuring emotional connection, taste match, and willingness to choose the music themselves. All three metrics were **statistically significant** (p < 0.05) above neutral baselines, confirming that the clustering-based avatar matching approach successfully aligns users with personas whose music reflects their real preferences.

---

## System Architecture & Technologies


| Component            | Technology                                                            |
| -------------------- | --------------------------------------------------------------------- |
| **Frontend & App**   | [Streamlit](https://streamlit.io/) (Python) with embedded HTML/CSS/JS |
| **Music Playback**   | Spotify Embed (iframe-based, no API auth required)                    |
| **ML Models**        | YDF (Yggdrasil Decision Forests) for ranking distributions            |
| **Algorithm**        | RankDist (dynamic programming for probabilistic ranking)              |
| **Data Processing**  | Python, pandas, NumPy, scikit-learn, Jupyter notebooks                |
| **Hosting**          | Azure Virtual Machine (Technion)                                      |
| **Containerization** | Docker                                                                |
| **Persona Images**   | AI-generated illustrations (to avoid using real individuals)          |


---

## Project Structure

```
G01- Final Project Submission/
│
├── README.md                       # This file
├── Technical Guide.md              # Deployment & maintenance instructions
├── User Guide.md                   # End-user walkthrough of the demo
│
├── Developer Guide/
│   ├── Developer Guide.md          # Code architecture, algorithm details, file descriptions
│   └── Developer Guide Files/
│       ├── Part 1 - Demo/
│       │   ├── demo files/         # Streamlit app (Python pages, CSV data, images)
│       │   │   ├── welcome.py      # Entry point — run with: streamlit run welcome.py
│       │   │   ├── *.py            # Demo pages (classification, persona, recommendations, etc.)
│       │   │   ├── csv_files/      # Song data, persona names, classification weights
│       │   │   ├── alg_results/    # Pre-computed RankDist results (50 sets × 5 personas)
│       │   │   ├── Personas_images/# AI-generated persona profile pictures
│       │   │   └── requirements.txt
│       │   ├── Developement_files/  # Notebooks for result preparation, original data
│       │   └── Ranking_in_RS_with_Uncertain_Scores/  # RankDist algorithm implementation
│       └── Ranking_in_RS_with_Uncertain_Scores/      # Algorithm package (cloned repository)
│
└── Data Research/
    ├── Data Research.md            # Full data exploration & modeling documentation
    └── Data Research - Files/
        ├── Part 1 - Data Exploration and Analysis/   # Clustering, PCA, persona modeling
        ├── Part 2 - Human Research/                  # Validation study notebooks & results
        ├── Part 3 - Distribution Model/              # YDF training, model selection, per-cluster models
        └── Part 4 - Data Reduction and Filtering/    # Filtering, evaluation, score analysis
```

---

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Run Locally

```bash
cd "Developer Guide/Developer Guide Files/Part 1 - Demo/demo files"
pip install -r requirements.txt
streamlit run welcome.py
```

### Run with Docker

```bash
docker build -t recforus .
docker run -d -p 8080:8080 recforus
```

---

## References

- **Paper:** Coral Scharf, Avi Gal. *A Rank-Based Approach to Recommender System's Top-K Queries with Uncertain Scores.* Proceedings of the VLDB Endowment, Vol. 18. [PDF](https://www.vldb.org/pvldb/vol18/p5267-gal.pdf)
- **RankDist Implementation:** [github.com/authorAnonymousGit/Ranking-in-RS-with-Uncertain-Scores](https://github.com/authorAnonymousGit/Ranking-in-RS-with-Uncertain-Scores)
- **YDF (Yggdrasil Decision Forests):** [ydf.readthedocs.io](https://ydf.readthedocs.io/)

---

## Team & Acknowledgements

This project was developed as a final-year capstone project at the **Technion — Israel Institute of Technology**, under the supervision of **Prof. Avi Gal** and in collaboration with **Coral Scharf**, the author of the RankDist algorithm.

The interactive demo was designed and presented at the **VLDB 2025** conference.