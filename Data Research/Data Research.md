# Data Research - Interactive Demo System

# for Rank-Based Recommender Systems

# with Uncertain Scores.

## Table of Contents:

- Introduction
- Data Exploration and Analysis - Introduction
- 1. Initial Data Exploration: Spotify Million Playlist Dataset Challenge
- 1. Data-Driven Personalization: Initial Data Exploration
- 1. Data Filtering for Persona Modeling
- 1. Persona Modeling via Dimensionality Reduction and Clustering
- 1. Playcount Normalization and User Classification Simulations
- 1. Refined Normalization Strategy and Final Track Selection
- 1. Cluster to Avatar Mapping: Final Overview
- Human Research Validation: Evaluating the Accuracy of Avatar Classification
- Distribution Model Creation
- Step 1: Data Engineering:
- Step 2 - Algorithm Selection:
- YDF Testing
- Additional Model Experiments
- Data Reduction and Filtering
- Rankdist Resources and Methods used in the next notebooks:
- Final Aggregation of Clustered Results for 30-Track Sets
- Evaluate Sample Scores
- Results Analysis....................................................................................................

## Introduction

In recent years, recommender systems have become an integral part of how users
interact with digital platforms, shaping decisions across domains such as music, e-
commerce, and media consumption. However, most recommendation algorithms rely
on deterministic scores and assume that user preferences can be captured with
certainty. This assumption often fails to reflect the ambiguity and incompleteness
inherent in real-world feedback. Addressing this gap, the research conducted by
Coral Scharf under the supervision of Prof. Avi Gal introduces a novel framework for
rank-based recommendation under uncertainty, proposing an algorithm called
RankDist. Rather than relying on fixed scores, RankDist computes the probability
that an item appears at a specific rank across many possible worlds, enabling top- *k*
recommendations that are robust to noisy or missing data.

Building on this research, the goal of our project was to design and develop an
interactive demo system that both visualizes and operationalizes these theoretical
insights. The system was designed as a hands-on, web-based experience-allowing
users to engage with the algorithm by classifying their musical preferences, exploring
song recommendations, and even competing against the algorithm by acting as a
recommender themselves. Through this interaction, users not only experience the
logic behind probabilistic ranking, but also gain intuitive insight into how uncertainty-
aware systems can personalize results more effectively than traditional deterministic
approaches.

To make this vision a reality, we grounded our demo in real-world music data and
user feedback, focusing on three core challenges: constructing meaningful musical
personas, classifying users in real time, and powering the recommendation logic
through data-driven techniques. The following sections detail the data exploration
process, system architecture, and the interactive design that enabled us to bring
theory to life.

## Data Exploration and Analysis - Introduction

Unlike standard development projects, this initiative is rooted in academic research
conducted at the Technion, based on the RankDist algorithm introduced by Coral
Scharf under the supervision of Prof. Avi Gal. As a research project, its primary focus
was not on long-term product deployment or data infrastructure maintenance, but
rather on exploring and validating a novel theoretical framework for recommendation
under uncertainty. Consequently, **a significant part of our documentation centers
on the complementary data investigation that supports this research**. This
includes a dedicated exploration of the datasets, methodological filtering and
modeling decisions, and a human-subject validation experiment designed to
evaluate the accuracy of our classification approach.

A core challenge in developing our interactive demo was selecting and preparing the
right data to bridge theoretical concepts with a real-world, user-friendly experience.
The RankDist algorithm operates on uncertain scores and probabilistic ranking-

concepts that require structured, meaningful data to demonstrate effectively. Our
data analysis was therefore guided by three key objectives.

First, to enable real-time user classification into musical personas, we needed a rich,
diverse dataset-large enough to reflect a wide range of music preferences, and
structured enough to support meaningful clustering. This allowed us to model user
behavior based on audio features and genre metadata, ultimately creating a multi-
persona framework that captures nuanced listening styles.

Second, the dataset had to balance analytical value with human engagement. It had
to be compelling enough for users to connect with-through familiar song choices and
relatable genres-while still enabling rigorous experimentation with probabilistic
models, distribution-based predictions, and quality evaluation.

Together, these goals shaped our data research process and ensured the demo
could serve both as a scientific proof of concept and an interactive showcase. The
following sections describe how we selected, structured, and applied the data to
meet these goals.

The full research process behind our data exploration and modeling is documented
in the accompanying Jupyter Notebook titled **"Music Taste Modeling with
Clustering & ML.ipynb"** , which is included in the project submission files.

## 1. Initial Data Exploration: Spotify Million Playlist Dataset Challenge

At the outset of our project, we selected the Spotify Million Playlist Dataset
Challenge as the foundation for building our recommendation system. With over one
million playlists and a vast diversity of songs, this dataset initially seemed ideal for
demonstrating the capabilities of the RankDist algorithm. However, working with the
dataset introduced several research and technical challenges that significantly
impacted our progress and ultimately led us to switch to a more suitable dataset.

Retrieving Metadata via the Spotify API:
The dataset itself contains only basic metadata for each track within a playlist such
as track_name, artist_name, album_name, duration_ms, and Spotify URIs (e.g.,
track_uri, artist_uri).
{
"track_name": "Toxic",

"artist_name": "Britney Spears",

"track_uri": "spotify:track:6I9VzXrHxO9rA9A5euc8Ak",

"album_name": "In The Zone",

"duration_ms": 198800

}

However, it lacks deeper musical attributes like genre classification, audio features
(e.g., danceability, energy, valence), and popularity metrics. To retrieve this richer
information, we had to integrate with the Spotify Web API and send requests for
each individual track.
This process involved:

- Authenticating with Spotify using OAuth tokens.
- Writing Python scripts to send API requests for each track, album, and artist URI.
- Normalizing and structuring the returned JSON metadata into tabular format for
  further analysis.
- Inferring the genre of each song based on the genres of its associated artists -
  since Spotify assigns genres at the artist level, not the track level. To implement
  this, we extracted each artist’s ID from the playlist data and used the Spotify API
  to retrieve their genre information. Since genres are assigned at the artist level,
  each song inherits the genre tags of its primary artist. We then mapped each
  track name to its corresponding list of genres, creating a song-to-genre
  dictionary.

This workflow was necessary for enriching the dataset and enabling genre-based
modeling and user persona classification. However, it introduced significant
complexity, especially when dealing with edge cases like songs with multiple artists
or ambiguous genre mappings.

Why the Dataset Was Ultimately Inadequate:

Despite our efforts, we encountered two major limitations that made this dataset
incompatible with our goals:

**1. Lack of Playcount Information:**
    The dataset only records whether a song appears in a playlist, without indicating
    how many times the user actually listened to it. This is a critical shortcoming
    when working with RankDist, which produces a personalized ranking of songs for
    each user. Without playcounts, two songs - one played 10,000 times and another
    played just once - would be treated equally. This lack of granularity introduced
    substantial noise and biased the ranking output.
**2. API Rate Limits and Data Loss:**
    Since the dataset includes millions of tracks, we had to send a massive number
    of API requests to collect the necessary metadata. However, Spotify imposes
    strict rate limits on API usage. After a certain number of requests, we were
    temporarily blocked - likely because our automated access was flagged as bot
    activity. As a result, we were unable to retrieve metadata for a large portion of the
    songs, leading to significant data loss and inconsistencies in our dataset.

**Conclusion: Transition to a Different Dataset:**

Due to these critical limitations. we concluded that the Spotify Million Playlist Dataset
was not suitable for our project. These issues made it impossible to create
meaningful probabilistic rankings or offer truly personalized recommendations.

**Transition to New Datasets: User Listening History & Music Info**

After encountering critical limitations with the Spotify Million Playlist Dataset -
particularly the lack of playcount data and the need for API-based metadata
extraction - we transitioned to working with two well-structured and complementary
datasets: **User Listening History** and **Music Info**. Together, these datasets
provided a complete, scalable, and reliable foundation for developing our
uncertainty-aware recommendation system based on the **RankDist** algorithm.

**Dataset Structure and Integration**

These two datasets were specifically chosen because they align perfectly via a
shared key: the track_id.

- The **User Listening History** dataset contains entries of the form (track_id,
  user_id, playcount), providing direct information on how many times each user
  listened to a given track.
- The **Music Info** dataset includes comprehensive metadata for each track -
  such as title, artist, genre, year, and audio features like danceability, energy,
  valence, tempo, and more.

This structure completely eliminates the need for external API calls. All relevant data
is self-contained, which allowed us to focus on building our system rather than
dealing with incomplete metadata or API constraints.

**How This Solves the Previous Challenges**

1. **Playcount Information for Personalization**
  RankDist relies on personalized rankings, which require knowing how strongly
    a user prefers each song. With playcounts, we can capture listening intensity
    and distinguish between songs a user briefly sampled versus songs they
    listened to repeatedly.
2. **No API Limitations or Data Loss**
  All metadata is already included in the datasets, removing the need for
    external API calls and eliminating the risk of rate limits or missing data.
3. **Rich and Diverse Dataset for Robust Modeling**
  The wide variety of users, genres, and artists in the dataset allows us to build
    rich and diverse musical personas. This is essential for modeling a broad

```
range of listening preferences and ensuring that our recommendations reflect
real-world user diversity.
```

1. **Seamless Integration and Efficient Processing**
  A shared track_id key ensures smooth merging between datasets,
    streamlining preprocessing and enabling faster, cleaner analysis.

## 2. Data-Driven Personalization: Initial Data Exploration

A foundational step in building our interactive recommender system was the
exploration and preparation of a dataset that would support meaningful, personalized
rankings. To achieve this, we began by combining two sources: user listening history
(User Listening History.csv) and song metadata (Music Info.csv). These were
merged using the shared track_id key, resulting in a comprehensive dataset that
included both behavioral and musical attributes.

Following the merge, we removed rows with missing values in key metadata fields,
particularly tags and genre, to ensure that the remaining data was clean, consistent,
and usable for downstream modeling. The resulting dataset contained over 6 million
rows and 23 columns, including user identifiers, playcounts, audio features (such as
danceability, valence, and tempo), and categorical metadata (such as artist, genre,
and year).

**Dataset Structure**

A sample of the dataset structure is as follows:

```
Column Type Description
```

```
track_id object Unique identifier for each track
```

```
user_id object Unique identifier for each user
```

```
playcount int Number of times the user listened to the track
```

```
name object Track name
```

```
artist object Artist name
```

```
genre object Primary genre of the track
```

```
Danceability <...> tempo float Audio features extracted from the Spotify API
```

For example, one entry might include:
track_id: TRIRLYL128F42539D1, user_id: b80344d063b5ccb3..., playcount: 1,
name: Nothing From Nothing, artist: Billy Preston, genre: RnB, year: 2010,
danceability: 0.585, valence: 0.939, tempo: 102.792, etc.

**Genre Feature Engineering (One-Hot Encoding)**

To incorporate genre information into the modeling pipeline, we applied one-hot
encoding to the genre column. This transformation created a new binary column for
each unique genre, indicating whether a given track belonged to that genre. The
original genre column was retained to maintain interpretability.

This representation enabled us to:

- Use genre data as structured input in later components such as PCA
  clustering.
- Build genre-aware user personas by incorporating genre presence into the
  user-feature matrix.

**User Interaction Statistics**

We conducted an initial profiling of user activity to understand engagement levels
across the dataset:

- Total number of unique users: 890,
- Maximum number of interactions by a single user: 437
- Minimum number of interactions: 1
- Average number of interactions per user: 7.

These results revealed a highly skewed activity distribution. Most users had minimal
interactions, while a small group of users was responsible for a disproportionately
high volume of listening activity. This imbalance was considered in later filtering and
modeling stages.

**Global Listening Trends**

We aggregated playcounts across all users to identify the most globally popular
tracks. The top 20 tracks by total playcount were:

These songs served as reference points for understanding general trends and
validating the alignment of recommendations with real-world popularity.

**Visual Exploration**

We employed two key visualizations to analyze feature relationships and content
distribution:

**Correlation Heatmap of Numerical Features:**

We generated a correlation matrix between the main audio features, such as
energy, loudness, danceability, valence, and acousticness. As expected, some
features exhibited moderate correlation (e.g., energy and loudness ~0.78), while
most others were weakly correlated, indicating that each feature may contribute
unique information to the model.

**Genre Distribution:**

As a first step, we examined the representation of different genres in the original
dataset to understand the diversity and distribution of musical content. The countplot
of the genre column revealed a clear imbalance: a few genres dominated the
dataset, while many others were sparsely represented.

To avoid this skew from affecting the creation of user personas, we introduced
filtering steps aimed at reducing genre imbalance. By retaining only songs with
sufficient representation across genres, we ensured that the input to the clustering
process would be more balanced and reflective of diverse musical preferences.

## 3. Data Filtering for Persona Modeling

Before generating user personas, we aimed to create a high-quality, representative
dataset by filtering out noisy, sparse, or biased data. Throughout the development
process, we tested various filtering strategies and parameter combinations. The
version documented below reflects our final filtering pipeline, which produced the
most consistent and interpretable results in subsequent modeling and evaluation
stages.

The purpose of this filtering stage was to:

- Focus on **engaged users** with sufficient listening history.
- Remove **low-quality user-track interactions** (e.g., one-time plays).
- Reduce **genre imbalance** to ensure fair representation of diverse music
  styles in the persona modeling process.

**Step 1: Aggregation of User-Track Interactions**

We began by aggregating the raw interaction data by (user_id, track_id), computing
the **mean playcount** for each unique user-track pair. This step was important to
remove redundancy (e.g., same user-track entries recorded multiple times) and to
summarize listening behavior in a compact format.

This merge also reattached relevant song metadata (e.g., genre) to the aggregated
interaction data, ensuring that filtering could later take genre into account.

**Step 2: Genre-Aware Playcount Thresholding**

At this stage, we filtered the dataset based on **playcount thresholds** that were
**dynamically adjusted per genre**. This was done to address the fact that listening
patterns vary widely across genres - for instance, rock tracks tend to be replayed
more often than niche genres.

We defined the following rules:

- **Rock** : playcount > 4.5 * base_threshold
- **Electronic** : > 2 * base_threshold
- **Metal/Country** : > 1.5 * base_threshold
- **Pop** : > 0.5 * base_threshold (more lenient due to lower repeat-listening
  behavior)
- **Other genres** : > base_threshold

With a base threshold of 2, the filtering logic ensured that only strong user-track
interactions were preserved - **relative to the genre’s expected engagement level**.

**Resulting dataset:**

**Step 3: Filtering Low-Activity Users**

Next, we applied a user-level filter to retain only users with at least **10 meaningful
interactions** (after the previous filtering). This ensured that each user had sufficient
data for later modeling tasks like clustering and embedding.

**Resulting dataset:**

This step helped eliminate casual or one-off users and created a focused subset of
**active and consistent listeners**.

**Step 4: Post-Filtering Genre Balance Check:**

To assess the effect of our filtering pipeline, we visualized the distribution of genres
in the final dataset. As shown in the chart below, the distribution became
substantially more balanced compared to the raw dataset. Dominant genres were
reduced, and less common genres gained stronger relative representation.

This balance was crucial to avoid biasing the clustering algorithm toward a few
popular genres, and to ensure that the final user personas would reflect diverse
musical tastes.

## 4. Persona Modeling via Dimensionality Reduction and Clustering

Following the filtering phase, we constructed user personas based on their musical
preferences. This process included aggregating audio features per user, reducing
dimensionality using Principal Component Analysis (PCA), and applying KMeans
clustering to identify distinct user groups. These steps allowed us to segment the
user base into interpretable and behaviorally coherent personas.

**Step 1: Aggregating User Preferences**

We first created a high-level profile for each user by calculating the **mean** of 11 audio
features across all tracks they had meaningfully interacted with. These features
were: danceability, energy, tempo, valence, loudness, speechiness, acousticness,
instrumentalness, liveness,key, mode

This produced a matrix of **3,660 users × 11 features** , capturing the overall musical
tendencies of each user. We did **not** apply playcount-based weighting at this stage,
to avoid skewing results toward high-frequency listening and to maintain equal
feature contribution per user.

**Step 2: Dimensionality Reduction with PCA**

To enable both visualization and efficient clustering, we applied **Principal
Component Analysis (PCA)** to reduce the feature space from 11 dimensions to 2.
PCA identifies directions of maximum variance in the dataset and projects the data
accordingly:

1. **PC1** captures the strongest source of variation among users.
2. **PC2** is orthogonal to PC1 and captures the next largest variation.

Prior to PCA, we standardized the features to ensure equal contribution from all
attributes. We also removed 117 outlier users based on a Z-score threshold of 3 to
stabilize the projection.

Each point in the resulting 2D PCA space represents a user, where proximity implies
similar listening behavior.

**Step 3: Clustering with KMeans (k = 5)**

We then applied **KMeans clustering** to the 2D PCA output to group users into
distinct musical personas. After extensive experimentation with different values of k,

we chose **k = 5**. This decision was supported by visual consistency: across various
random seeds and even when subsetting the data, the resulting cluster shapes and
distributions remained stable. This suggested that five clusters captured the core
variation in user behavior without overfitting.

In this visualization:

1. Each point is a user.
2. Colors represent assigned clusters.
3. Red stars mark the centroids - the "average" user in each persona.

**Step 4: Distance to Centroid and Percentile Ranking**

To enrich the cluster representation and support downstream evaluation (using
RankDist), we computed each user's **Euclidean distance to their cluster centroid**.
This distance quantifies how typical or unique a user is within their cluster:

1. A shorter distance indicates that the user closely matches the core
  characteristics of their persona.
2. A longer distance may suggest hybrid or atypical preferences.

We then assigned **percentile ranks** within each cluster based on these distances.
Users were divided into deciles:

1. Percentile 0: closest to centroid (most representative)
2. Percentile 90: farthest (least typical)

These ranks were later used to evaluate whether users who are closer to the
centroid receive better recommendations, and to test if centrality correlates with
attributes like playcount or audio features.

Example:

Certainly. Here is the full, professional write-up tailored for Word documentation,
**without emojis or code blocks** , and following the exact structure you asked for:

## 5. Playcount Normalization and User Classification Simulations

**5.1. What is Playcount and Why Normalize It?**

The field "playcount" refers to how many times a specific track was played by users.
While this metric provides valuable information about song popularity, it is also
inherently biased. Some songs have extremely high playcounts, while many others
have low or negligible ones. Furthermore, differences in cluster size or user activity
levels can skew results.

Normalization is applied to mitigate these effects and to enable fair comparison of
song popularity across clusters. Without normalization, larger clusters with more
users or higher engagement would dominate the analysis, hiding important patterns
or niche preferences from smaller clusters.

**5.2. Where is Normalized Playcount Used?**

Normalized playcount is used specifically in the **User Classification Phase** of the
system. During the interactive demo, normalized values are used to select the top
representative songs for each cluster. This ensures that the classification process is
based on songs that best reflect the core characteristics of each musical persona,
improving the accuracy of user-to-cluster assignment.

**5.3. Explored Normalization Methods**

To account for varying user counts and play activity levels in each cluster, we initially
explored and implemented several normalization strategies using custom Python
functions. Through experimentation, we evaluated the impact of each method on

song ranking consistency and user classification results. The following approaches
were considered:

**1. Relative Normalization**
    - Formula: normalized_playcount = song_playcount / total_cluster_playcount
    - Description: Calculates a song’s share of the total playcount within its cluster.
    - Use case: Useful for identifying dominant tracks in each cluster.
    - Limitation: Comparisons across clusters are biased by total activity levels.
**2. Per User Normalization**
    - Formula: normalized_playcount = song_playcount /
       number_of_users_in_cluster
    - Description: Adjusts for cluster size by dividing playcount by number of users.
    - Use case: Provides a more user-centric view of song popularity.
    - Advantage: Reduces bias caused by clusters with disproportionate user
       counts.
**3. Z-score Normalization**
    - Formula: normalized_playcount = (song_playcount - mean) /
       standard_deviation
    - Description: Standardizes values by measuring deviation from the cluster
       mean.
    - Use case: Highlights unusually popular tracks relative to cluster norms.
    - Advantage: Identifies statistical outliers in a consistent way.
**4. Min-Max Scaling**
    - Formula: normalized_playcount = (song_playcount - min) / (max - min)
    - Description: Scales all playcounts within a cluster to a 0-1 range.
    - Use case: Useful for visualizations and comparative metrics.
    - Limitation: Highly sensitive to outliers.
**5. Global Ratio Normalization**
    - Formula: normalized_playcount =
       total_playcount_for_song_across_all_clusters / global_total_playcount
    - Description: Measures each song’s popularity on a global scale.
    - Use case: Helps compare local trends to overall musical preferences.

- Advantage: Highlights universally recognized songs, independent of cluster.

**5.4. User Classification Function**

To match new users to a musical persona, we used in the demo a classification
function that considers user preferences over a set of sampled tracks. Each track is
associated with a weight vector that reflects its relevance to each of the predefined
clusters. These weight vectors were computed in advance based on the song’s
normalized playcount across clusters, ensuring that each vector captured how
strongly a song represents each persona.

**The classification process works as follows:** for each track the user liked, its
weight vector is added to a cumulative score across clusters: For each disliked track,
the same weight vector is subtracted. After processing all selected tracks, the cluster
with the highest cumulative score is chosen as the best match. This logic provides a
lightweight yet effective way to match users to their most compatible music persona,
based on simple binary input (like / dislike ).

**To perform this classification, we selected a set of 10 representative tracks - 2
randomly sampled songs from each of the 5 clusters.** The goal was to ensure
broad coverage of musical personas while avoiding repetition across clusters.

The sampling process began by identifying the top-ranked songs in each cluster
based on raw playcount values. These were considered the most representative
tracks within each persona. During our testing and evaluation phase, we applied
different normalization functions to these playcount values to investigate which
normalization method would best reflect true user engagement and produce the
most coherent rankings.

From each cluster playcount-ranked list, we manually examined the top songs to
assess both their familiarity and their alignment with the cluster’s unique musical
profile. We prioritized tracks that were recognizable and that effectively represented
the sound of their respective cluster.

To maintain clarity and separation between personas, we enforced a strict no-overlap
policy: even if a song appeared among the top candidates in multiple clusters, it was
assigned to only one. This ensured that the final 10-song set contained distinct, non-
redundant selections.

This song selection and weighting methodology was used both in the real-time demo
system and in our offline simulation tests. It allowed us to evaluate the effectiveness
of each normalization strategy in supporting user classification while preserving the
diversity and integrity of each musical persona.

**5.5. How We Validate Classification Accuracy: Simulation Framework**

To assess whether the classification mechanism reliably matches users to
appropriate clusters, we implemented two types of simulations:

**A. Simple Simulation - Random Preferences**

This simulation models generic users with no specific music taste and measures how
often each cluster is selected.

- **Track Sampling** : Randomly samples a fixed number of unique songs from
  each cluster, avoiding duplicates by track or artist.
- **Preference Assignment** : Assigns each track a like (1) or dislike (0) at
  random.
- **Classification** : Uses the classification function to determine the best-
  matching cluster.
- **Repetition** : Repeats the process multiple times (e.g., 1000 iterations) to
  observe trends.
- **Output** : A bar chart showing how often each cluster was selected.

Purpose: This method helps detect whether the classification process contains any
inherent biases. For example, a consistent preference toward one cluster may
indicate an imbalance in the underlying data or weight vectors.

**B. Smart Simulation - Genre-Based Preferences**

This simulation incorporates a more realistic model of user behavior by simulating
genre-based preferences.

- **Track Sampling** : Same as the simple simulation.
- **Preference Assignment** : Instead of relying on random assignment,
  preferences were assigned based on each song’s genre using a predefined
  probability table. This method allowed us to simulate more realistic user
  behavior in our evaluation phase.

Following an extensive analysis of genre popularity trends and listening patterns-
both from our dataset and external benchmarks-we defined a set of preference
probabilities that reflect how typical users might respond to each genre. These
probabilities were tailored to resemble the behavior of likely participants in the demo
environment (e.g., conference attendees), aiming to increase the ecological validity
of the simulation.

The final genre-based preference model is shown below:

- **Classification** : Based on the genre-weighted preferences, the function
  determines the most fitting cluster.
- **Repetition** : Multiple runs are performed to build a robust distribution.
- **Output** : A bar chart showing the frequency of each cluster being selected.

Purpose: This simulation allows us to test whether users with specific genre
preferences are consistently matched to the appropriate musical persona. It
evaluates whether the system can distinguish between user types based on their
tastes.

## 6. Refined Normalization Strategy and Final Track Selection

**6.1 Initial Approach: Standard Min-Max Normalization**

After the initial simulation phase, we adopted standard **Min-Max normalization** as
our first strategy for normalizing playcount values. This method provided relatively
good classification performance and, importantly, did not return negative weights-
unlike Z-score normalization, which negatively affected classification due to the
presence of negative values in the weight vectors.

**Results of both simulations using standard Min-Max normalization:**

- Simple simulation:
- Smart simulation:

**6.2. Problems Identified with Standard Min-Max**

Despite its effectiveness in avoiding negative weights, standard Min-Max
normalization led to several important problems:

1. **Disproportionate scaling**
  When one song had an extremely high playcount, it received the maximum
    normalized score (e.g., 0.9), while all other songs-even moderately popular
    ones-were pushed toward the lower bound (e.g., 0.1). This exaggerated the
    influence of a single song.
2. **Right-skewed data distortion**
  Music playcount data is inherently right-skewed. Applying linear normalization
    to such data did not preserve meaningful relative differences in the mid and
    lower ranges.
3. **Poor resolution at the bottom end**
  Many tracks with relatively low-but still meaningful-playcounts ended up with
    nearly indistinguishable normalized values, making them difficult to rank and
    compare.

These issues affected both the clarity of the top song lists and the balance of our
classification outputs.

**6.3. Why We Introduced Log-Based Normalization**

To solve the above issues, we added a logarithmic transformation (log1p) prior to
applying Min-Max normalization. This combination improved both the interpretability
and performance of the normalized scores:

- It compressed extreme values, reducing the dominance of outlier tracks.
- It expanded the range of lower values, providing finer resolution across the tail
  of the distribution.
- It maintained the order of tracks, as logarithmic scaling is monotonic.
- It improved simulation fairness by creating more balanced score distributions
  across clusters.

We then applied **Min-Max scaling over the log-transformed values** , using a
customized range of **[0.5, 0.9]** instead of the standard [0.1, 0.9], to avoid very low
weights and ensure better comparability across clusters.

**Results of both simulations using Log + Min-Max scaled normalization**

- Simple simulation:
- Smart simulation:

**6.4. Refined Top Songs Selection Process**

After selecting Log + Min-Max normalization as the preferred approach, we rebuilt
the top songs list for each cluster based on the updated weights.

- For each cluster, we extracted the **top 15 tracks** based on normalized
  playcount.
- We ensured that **no track appeared in more than one cluster** , to maintain
  distinctiveness of the personas and avoid classification ambiguity.
- This selection was done using a custom function
  (get_top_songs_minmax_exclude_tracks) that accepted a list of previously
  selected tracks to dynamically avoid overlaps during the selection process.

**6.5. Final Output: Weighted Track Vectors**

The final output of this process was a dictionary of songs and their corresponding
**weight vectors** across clusters.

- Each of the 75 selected songs (15 × 5 clusters) was assigned a weight vector
  showing its relevance to each cluster.
- These vectors were used both in the **interactive demo** , to classify users in
  real-time based on their preferences, and in the **offline simulation**
  **framework** , to evaluate classification robustness.

## 7. Cluster to Avatar Mapping: Final Overview

Following the entire data exploration and modelling process, we successfully
classified users into five distinct clusters, labelled 0 through 4. For each cluster, we
assigned a unique avatar to visually represent the corresponding musical persona
within the demo system. Below, we present each cluster alongside its matched
avatar, as featured in the interactive demo experience.

And with that - here are the Avatars:

## Human Research Validation: Evaluating the Accuracy of Avatar Classification

To assess the reliability and effectiveness of our avatar-matching model, we
conducted a human research study involving 37 participants. The goal was to
examine whether the avatars generated by our clustering model accurately reflected
the participants’ real musical preferences.

**Participant Selection and Diversity**

Before running the actual study, we briefly interviewed each participant to
understand their general music preferences. This step ensured a diverse pool of
users with varying musical tastes. Our goal was to avoid a biased sample (e.g., only
pop lovers) and to test the effectiveness of all five avatars, each of which represents
a distinct musical persona.

**Experiment Procedure**

Each participant interacted with the first two phases of our demo system:

1. **Preference Rating Phase**
  Participants were presented with a playlist of 10 songs and asked to indicate
    whether they liked or disliked each one.
    *(This phase was used to classify the participant and assign them to a*
    *matching avatar).*
2. **Getting to Know the Avatar**
  Based on their responses, each user was matched to one of five avatars. The
    user was then shown a list of songs that the assigned avatar “enjoys” and
    asked to indicate which songs they recognized.
    This step allowed the user to become familiar with the avatar’s musical profile
    before proceeding to evaluation.

**Measuring Avatar Fit: Post-Interaction Questions**

After the avatar introduction, we asked participants to answer three evaluation
questions to assess how well the assigned avatar matched their musical taste:

1. **Overall Connection**
  *To what extent did you feel connected to the music that was played for you?*
    *Scale: 1 (Not at all) - 5 (Very much)*
2. **Match to Personal Taste**
  *To what extent do you feel the music matched your personal musical taste?*
    *Scale: 1 (Very different) - 5 (Very similar)*
3. **Would You Choose It Yourself?**
  *If you were choosing music on your own, would you choose to listen to these*
    *songs?*
    *Answer options: Yes / No*

These questions provided a subjective measure of how closely the avatar’s taste
aligned with each user’s actual preferences.

**Response Dataset**

All participant responses were recorded in a structured dataset containing:

- user_id
- timestamp
- assigned_cluster (avatar)
- q1_response, q2_response, q3_response

This dataset will be used in the next step of our analysis, where we will perform
statistical evaluations of user feedback.

All participant responses and final research results are compiled in the Excel file
titled **“Final_Significant_Results.xlsx”**.

**Descriptive Analysis**

We began by analyzing the distribution of participants across the five avatar clusters.
Each cluster (0 to 4) was represented, with Cluster 2 containing the highest number
of users and Cluster 3 the fewest. This distribution not only supports our goal of
evaluating the model across a diverse set of user profiles, but also reflects a

relatively balanced segmentation across clusters, with no group significantly over or
under represented indicating a well-structured and unbiased participant sample.

Next, we calculated the average scores and standard deviations for each of the three
evaluation questions across all clusters.

- **q1_response** (emotional connection to the music) showed relatively
  consistent results, ranging from a mean of 3.50 (Cluster 2) to 4.00 (Cluster 3).
  The standard deviations across clusters were moderate, indicating some
  variability in how emotionally connected participants felt, but with no extreme
  outliers.
- **q2_response** (match to personal taste) exhibited greater variation between
  clusters, with mean scores ranging from 3.29 (Cluster 1) to 4.33 (Cluster 4).
  The standard deviations, represented by the error bars in the chart, highlight
  that while some clusters had tighter agreement (e.g., Cluster 4), others (e.g.,
  Cluster 1 and 3) showed more dispersed opinions about musical fit.
- **q3_response** (would you choose this music yourself?) was a binary outcome
  (yes = 1, no = 0), so no error bars are shown. Nonetheless, the differences
  across clusters were notable, with Cluster 2 achieving the highest agreement
  (0.90) and Cluster 1 the lowest (0.57).

We then visualized the distribution of responses using KDE (Kernel Density
Estimation) plots:

- **q1_response** and **q2_response** distributions are centered between 3 and 5
  for all clusters, indicating generally favorable ratings.
- **q3_response** , as a binary variable, shows skewed distributions toward 1
  (agreement), especially for clusters 0, 2, and 4.

These visualizations confirm that responses are generally positive and consistent
across clusters, with no extreme deviations.

**Statistical Significance Testing**

- To determine whether participants rated their assigned avatars significantly
  above neutral baselines, we conducted one-sample, one-tailed t-tests:
  •  **q1_response** and **q2_response** were tested against a baseline value of
  **3.5** , slightly above the midpoint of the 1-5 scale.
  •  **q3_response** was tested against **0.6** , representing a threshold meaningfully
  better than chance (binary yes/no).
  These thresholds were intentionally set slightly above neutral to ensure that
  any significant results would reflect a confident and meaningful alignment
  between the avatars and participants' true preferences, rather than marginal
  or ambiguous outcomes.

All statistical analyses and visualizations were implemented and documented in the
accompanying Jupyter Notebook titled **“Research Analysis.ipynb”.**

**Interpretation:**
All three questions produced statistically significant results (p < 0.05), indicating that
participants consistently rated their avatar’s music as positively aligned with their
preferences.

**Conclusion**

- The average responses to all evaluation questions were significantly above
  the neutral baseline.
- The avatar classification model successfully assigned users to personas
  whose music aligned with their real-world preferences.
- The results offer strong statistical support for the effectiveness of the
  clustering-based avatar matching approach.

## Distribution Model Creation

After we defined our 5 avatars for the clusters, we could move on to the next step -
**create for each cluster valid input for Rankdist algorithm.** In this part, we
considered every cluster as independent data, and we worked on each cluster
separately because every cluster had different preferences and we wanted to fit for
every cluster a different model.

## Step 1: Data Engineering:

*Step 1.1: Remove Duplications*

We had to make sure that every song appears one time in every cluster, so we
summed the playcount of each song in every cluster to avoid song duplications
(every cluster is structured by multiple users, and a song may appear more than
once per cluster. We needed to avoid duplications for a song).

*Step 1.2: Create Label Scale*

The Rankdist algorithm works with ranking distribution, so we had to set for our data
a discrete ranking scale to have the ability to create a valid input.

We decided to use the playcount feature as the true ranking, and use it as a base to
the discrete scale. We assigned to each track a ranking label according to his
playcount percentage in the data. We used 10 labels, and assigned the label by the
song's percentile (songs with playcount lower than the 10th percentile got label 0,
songs with percentile in the range of 11-20 got label 1, and so on). It is important to
mention that as implied, a higher label means the avatar liked the song more.
The ranking distribution of the whole data presented in the following figure:

*Step 1.3: Process Our Data Sets*

To maximize the information from the data, we made 3 datasets for every cluster. We
looked at the "tags" feature:

We decided to process it to a one-hot vector representation (a binary vector used to
represent categorical data).

We created 3 datasets:

1. The original dataset (without the one-hot vector representation)
2. The dataset with the one-hot vector representation (replaced the "tags"
  column with the binary representation).
3. Dataset that includes only the one-hot vector representation (binary features
  only).

The purpose of this step was that when we will move on to search for a model, we
will run it on any of the datasets, and for every cluster we will take the dataset that
will give us the best results.

*Step 1.4: Feature Engineering*

After this, we continued to process our data:

- **Features Addition:** We added some features to our data sets to help the ML
  model classify better the ranking distribution:
  1. **PC1*PC2** - the multiply of the 2 PCA dimensions
  2. **valence_energy** - the multiply of valence and energy
  3. **is_central** - get 1 if it is in the 30% closest songs to the cluster centroid
  (the center of the cluster points) and 0 otherwise.
- **Keep numeric features only:** we wanted to avoid overfitting by removing all
  non-numeric columns such as track name, artist, genre, tags, and Spotify-
  specific identifiers, which do not contribute quantitative value to the model
  unless specifically encoded.
- **Cleaned Irrelevant Features:** We further removed numeric features that did
  not contribute to the classification task. We dropped duration_ms, mode, key,
  and time_signature. Additionally, we excluded total_playcount to prevent data
  leakage, as it directly influenced the label definition.

At the end of step 1, we had 15 datasets in total (5 clusters * 3 datasets for each
cluster = 15).

**Note:** we also ran this step without removing the non-numeric features, so we could
later recognize the unique ID of each song. As you can see in the files, we have 2
notebooks for this stage: *"create clusters csv aggregated"* and *"create clusters csv
aggregated all features"*.

## Step 2 - Algorithm Selection:

This part focused on training a model for each cluster individually, with the goal of
predicting the ranking distribution for a new song. More specifically, we aimed to
estimate the likelihood that a given song would receive each possible ranking label,
based on the preferences of users in that cluster.

To achieve this, we needed a machine learning model capable of learning from our
data and accurately producing ranking distributions. Early in the process, we defined
two key requirements for selecting a suitable model:

1. **Compatibility with tabular, numeric data -** Since our datasets were
  structured as numerical feature tables, we needed a model well-suited for this
    data type. After consulting with Coral, we learned that decision-tree and
    decision-forest models are particularly effective for such tasks.
2. **Support for probabilistic outputs across multiple classes** : Because the
  RankDist algorithm requires a probability distribution over ranking labels
    (rather than a single predicted label), the chosen model needed to return an
    N-dimensional probability vector, where each element represents the
    likelihood of the song being assigned a specific rank on a scale from 0 to N-1.

We found a model named YDF.
YDF is a gradient-boosted decision forest model and specifically designed to operate
efficiently on tabular, numeric datasets, making it an ideal candidate for our RankDist
preparation pipeline.

We evaluated several model architectures, including traditional decision trees,
ensemble methods like Random Forest and XGBoost, Hugging Face models, and
neural networks (additional details on the failed attempts will be explained later).
However, YDF stood out due to those key advantages:

1. YDF is optimized for tabular data and does not require extensive
  preprocessing for categorical values. Given that our final feature sets were
    numeric and already clean, YDF allowed us to directly feed in our data.
2. Unlike models that produce only a single predicted label, YDF returns
  probability distributions across all classes, which is essential for RankDist,
    where the output must represent the likelihood of each possible ranking label.

In addition, during the work with YDF, we discovered that YDF includes built-in
templates for hyperparameter tuning, which allowed us to experiment with multiple
configurations quickly. Specifically, we ran each dataset (per cluster) on:

- **simple YDF** - the default configuration.
- **better_defaultv1** - optimized for general tabular classification tasks.
- **benchmark_rank1v1** - a setting designed to maximize ranking performance
  on benchmark datasets.

This flexibility gave us the ability to fine-tune each model per cluster, choosing the
best-performing model/dataset combination empirically. So, we ran each of the data
sets we created on those 3 hyperparameters templates.

## YDF Testing

We ran the following algorithm, to find the best model for each cluster:

1. split the data to train and test sets
2. Create a model (one of the 3 explained above) and train it on the train set.
3. Run the model on the test set (note - this part returns both the distributions
  and the classification).
4. calculating accuracy. For each observation is the test set, we used argmax
  function on the distribution and compared it to the true label (1 if they are
    equal, 0 otherwise). The accuracy is the average of this calculation of the
    whole test set.

We executed this full training and evaluation process on each of the 3 datasets
(original, one-hot combined, one-hot only) for every cluster.
Additionally, for each dataset, we tested all three YDF model configurations (simple,
better_defaultv1, and benchmark_rank1v1).
This means that for every cluster, a total of 9 combinations (3 datasets × 3 model
templates) were evaluated.
From these, we selected the best-performing model-dataset pair based on the
evaluation metrics described below.

For every cluster, we saved the dataset and the model that gave us the highest
accuracy. We ran the following code on every cluster (The data sets and the models
are attached).

Although the YDF model yielded the best results, the accuracy achieved was still far
from our desired threshold. Despite continued data processing and experimentation,
the accuracy remained around **20%** , which, while significantly better than a random
classifier (which would give us roughly 10%), was still not satisfactory for our needs.
This discrepancy prompted us to investigate further, exploring potential adjustments
and improvements to see how we could enhance the model’s performance.

And as we continued to fine-tune the model, and even tested more models, we still
couldn't find a way to break this threshold of this accuracy. After a conversation with
Coral, we realized that **accuracy might not be the most appropriate metric** for
evaluating the performance of our models in a ranking context. Accuracy measures
how often the model's top predicted label matches the true label, which is suitable for
classification tasks, but it fails to capture the distributional similarity or the ordering of
preferences that are central to ranking tasks—especially when the model output is a
probability vector across ranking labels, and not a single class prediction.

So, we defined the following measures:

- **'exact_accuracy':** The original accuracy — the percentage of predictions that
  exactly match the true labels.
- **'ordinal_accuracy_1':** The percentage of predictions that are at most 1 rank
  away from the true label (abs(y_pred - y_true) ≤ 1).
- **'ordinal_accuracy_2':** The percentage of predictions that are at most 2 ranks
  away from the true label (abs(y_pred - y_true) ≤ 2).
- **'weighted_accuracy':** A custom metric that penalizes larger ordinal errors
  more heavily. It uses a quadratic penalty:
  penalty=(|y_true−y_pred|^2)+1
- **'mean_absolute_error':** The average absolute difference between the
  predicted and true labels. Lower values indicate better performance.
- **'average_accuracy':** The average of 'exact_accuracy', 'ordinal_accuracy_1',
  and 'ordinal_accuracy_2'.
- **'average_weighted_accuracy':** A weighted average of accuracy scores,
  emphasizing exact and near-exact predictions:
  (3*'exact_accuracy'+ 2*'ordinal_accuracy_1' + 'ordinal_accuracy_2')/6.

Where:

- y_true is the true label of a given track
- y_pred is the predicted level that the algorithm gave back, calculated by the
maximal probability in the vector (for example - if the algorithm predicted the vector
[0.4, 0.1, 0.5, 0, 0, ... 0] --> y_pred=2).

After some tries and research, we decided to select the best model according to the
measurement **"average_weighted_accuracy".** This metric provided a balanced
evaluation by emphasizing exact and near-exact predictions while still accounting for
larger ranking deviations.

Using this criterion, we ran the full evaluation pipeline for each cluster, identified the
top-performing model-dataset pair, and saved both the trained model and its
corresponding dataset. The best results for each cluster are summarized below:

Then, for every cluster, we created and saved the following files (as executed in the
notebook **find_best_model.ipynb** ):

- **best_model_cluster{idx}.ydf** - The trained YDF model that achieved the
  highest *average_weighted_accuracy* for the cluster.
- relevant_df_{idx}.csv- The training dataset used to fit the best-performing
  model for the cluster.
- relevant_test_df_{idx}.csv - The test dataset used to evaluate the best-
  performing model for the cluster.

Here, {idx} refers to the cluster index (0-4). These outputs ensure that for each
cluster, we retain the exact model, training data, and test data that produced the
highest **average_weighted_accuracy** score during evaluation.

This entire process was executed in the notebook *"find_best_model.ipynb".*

## Additional Model Experiments

Before finalizing YDF as our primary model, we experimented with several
alternative approaches, both feature-based and non-feature-based. These attempts
are documented in separate notebooks and summarized below.

Different ML Models Attempts.ipynb

**Input resource files:**

- Cluster{number}_encoded_df - Pre-processed feature sets for each cluster,
  used to train and evaluate various ML models.

Attempts to create distributions using feature-based ML models.

We have experienced different models as well. We tested them with 5 ranks. Some
of them are:

**NGBoost** - An ensemble boosting method that predicts full probability distributions
instead of point estimates, produces well-calibrated probabilities but sometimes
slightly lower accuracy. Avg accuracy for all clusters: 0.328.

**LightGBM (LGBMClassifier)** - A gradient boosting framework that builds decision
trees sequentially to minimize multi-class loss efficiently. It yielded competitive
accuracy and balanced error metrics across clusters. Avg accuracy for all clusters:
0.320.

**TabNet** - A deep learning model for tabular data using sequential attention to select
relevant features at each decision step. It achieved solid accuracy while being
interpretable in terms of feature importance. Avg accuracy for all clusters: 0.299.

**TabularModel** - A custom feed-forward neural network with multiple fully connected
layers and ReLU activations, trained using cross-entropy loss to predict discrete
rating categories. Avg accuracy for all clusters: 0.284.

While these models performed reasonably well, their output distributions were often
not well-aligned with the predicted ranks and tended to be too narrowly centered,
limiting their usefulness for our ranking-based evaluation.

ALS model Attempt.ipynb

**Input resource files:**

1. tracks_users_data.csv - Full original dataset used for ALS training.
2. one_hot_pca_k5.csv - Dimensionality-reduced one-hot encoded features.

**Output resource files:**

1. als all.csv - ALS predictions for the entire dataset.
2. als_clustered_{number}.csv - ALS predictions for each specific cluster.
3. als_min_clustered_{number}.csv - ALS predictions for clusters with minimum
  filtering applied.
4. cluster_{number}.csv - Cluster membership and related info.
5. als_cluster_{number}.csv - Final ALS predictions for the specified cluster.

In this file we attempted creating distributions by a model which is not feature based

- ALS.

We tried using the ALS (Alternating Least Squares) algorithm - a matrix factorization
algorithm that iteratively fixes one factor matrix while solving for the other, alternating
until convergence, to uncover latent features from sparse user-item interaction data.

We began by preparing the dataset, mapping user and track Ids to integer indices
and constructing a sparse confidence matrix from play count data. We then applied
the ALS algorithm, training it on this matrix to produce latent factor vectors for both
users and tracks. For each track, we computed scores across all relevant users by
taking the dot product of the track’s latent vector with user vectors, scaled and
binned these scores into rating categories, and converted the resulting counts into
probability distributions. Finally, we blended these with a prior distribution to smooth
sparse cases, producing a normalized probability vector for each track that captured
its expected rating profile across the user base.

Distribution of ALS scores across all tracks:

Example distribution for two tracks:

Top rated track in cluster 2 (the cluster with most users) - distribution of scores over
all the users and all of cluster 2 users:

Another 'middle rated' track - distribution of scores over all the users and all of
cluster 0 users:

In our results, the ALS-based score distributions often showed a sharp central peak
with little spread in the middle range, as seen in the histograms. This meant that
most users were assigned very similar scores for a given track, with few falling into
intermediate bins, leading to overly narrow probability distributions. Therefore, the
model struggled to capture nuanced differences in mid-level preferences, producing
distributions that were less informative for ranking than intended.

**Conclusion:** Overall, YDF outperformed the competition, with other models often
producing distributions misaligned with predicted ranks and too narrowly centered for
our needs.

## Data Reduction and Filtering

The following part is executed in the jupyter notebook " *Create distributions Analyze
and Filter.ipynb"*

**Input resource files:**

The following files are provided for each cluster (numbered from 0 to 4)

1. relevant_df_{number}.csv - Processed training data for the cluster, containing
  only the relevant tracks and their features for model training.
2. relevant_test_df_{number}.csv - Test set for the cluster, used to evaluate the
  trained model’s performance.
3. cluster{number}_encoded_df.csv - Full feature set for the cluster after
  encoding, used as input to generate predictions and probability distributions.
4. best_model_cluster{number}.ydf - Saved best-performing YDF model for the
  cluster, used to produce final predictions on the encoded data.

**Output resource files:**

1. df_{number}.csv - distribution for chosen tracks per each cluster.

The process begins with generating probability distributions for each cluster using
the best YDF model previously trained and selected. For every track in a cluster, the
model outputs a full probability vector over possible ranks. These results are linked

to their corresponding track information so they can be used in later evaluation and
visualization stages.

We saved the results for each cluster and continued to visualize in order to check
the clusters' structure, as well to spotlight tracks the model is least and most
confident about near the top ranks.

First, we projected each cluster with PCA and t-SNE methods to get two
complementary views. PCA gave us a quick, broad view of how tracks were
distributed in the feature space, while t-SNE provided a more detailed look at local
relationships between tracks. Together, they helped us visualize the structure of the
clusters before applying any filtering.

In this projection we mapped the tracks based on the predicted rank with the highest
probability.

t-SNE & PCA for each cluster:

```
Cluster t-SNE PCA
0
```

### 1

(^)
2

### 3

### 4

From these PCA and t-SNE plots, we saw that clusters often formed clear shapes,
with PCA giving a broad overview and t-SNE showing finer local patterns. This gave
us a quick sense of how well labels separated and guided our later filtering steps.

We also plotted the same projections with a binary label - is the rank with the highest
probability fits the real rank. This view highlights where correct (1) and incorrect (0)
predictions appear within the projection. While in some clusters incorrect points tend
to appear in sparser or more dispersed regions, the separation is not complete, and
both labels still overlap considerably.

```
Cluster t-SNE
0
```

### 1

### 2

### 3

### 4

To isolate low-confidence items, we filtered by the cumulative probability of the top- 5
ranks, keeping tracks with:

∑^4 𝑖= 0 𝑝𝑟𝑜𝑏𝑖≤ 0. 4 (for cluster 3 it's ≤0.45).

The t-SNE views suggested that most errors lie in these low-mass regions, and the
histogram of that sum showed a clear low-confidence tail. 0.40 cut into that tail
without removing too much data. Cluster 3 had generally lower top-5 mass, so we
relaxed the cut slightly to 0.45.

Errors were linked with lower probability on ranks 5-9, supporting the threshold. After
removing those tracks, we verified the choice by examining the correlation
heatmaps.

Cluster Heatmap
0

### 1

### 2

### 3

### 4

The heatmaps indicate that correct predictions tend to align with higher probability
concentrations, while errors are associated with lower ones, supporting the threshold
choice.

Finally, we saved the filtered subsets (“sends”) per cluster for reuse in later analysis
and the demo.

## Rankdist Resources and Methods used in the next notebooks:

Before we continue, it is crucial to explain some of the Rankdist algorithm, developed
by Coral Scharf.

The next notebooks use several external files that implement our core algorithm:

1. **run_algorithm_adjusted.py** - runs three Top-K selection methods ( *Relevant*
  *Set* , *Ordered List* , *Perfect Precision* ) on a given track sample. It takes
    probability distributions as input and returns the chosen Top-K tracks (ordered
    for *Ordered List* , unordered for the others).
2. **testing_u_top_k.py** - contains the *Perfect Precision* method, called by
  run_algorithm_adjusted.py.

These files work with probability data generated using RankDist, found in the
Ranking_in_RS_with_Uncertain_Scores folder. RankDist is a dynamic programming
algorithm that calculates the probability of each track’s ranking position, forming the
basis for the selection methods. The folder was cloned from Coral Scharf's github
repository.

Further explanations are provided in the developer guide.

The following notebooks also calculate the precision for the three methods appearing
in the demo.

To evaluate, we applied the following scoring methods to calculate the accuracy of
the samples.

For a given subset of *N* tracks, we determine the true Top- *K* tracks by calculating the
following:

Each method supplies its own predicted Top- *K* tracks, and we apply the following
calculations:

- **Relevant Set** - We calculate the percentage of true Top- *K* tracks that also
  appear in the predicted Top- *K* , ignoring order. The calculation:
 {𝑇𝑟𝑢𝑒 𝑇𝑜𝑝−𝐾} ∩ {𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝 𝐾}
    𝐾
- **Ordered List** - By normalized DCG. We used the DCG method from the
  article, which assigns higher value to correctly ranked tracks near the top of
  the list, with the value decreasing as the position goes down. We then
  Normalized the DCG by dividing the score of the predicted list by the ideal
  DCG score - the score obtained if all tracks were in perfect order.
  The calculation:
 ∑𝐾𝑖= 1 𝑔(𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑log (𝑖+^ 𝑇𝑜𝑝 1 )−𝐾𝑖)

∑𝐾𝑖= (^1) log𝐾+ (𝑖^1 +− 1 𝑖)

```
Where g(𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝−𝐾𝑖) ∶= If True Rank <= K then: K + 1 - True Rank.
Else: 0.
```

- **Perfect Precision** - A binary score, 1 if all Predicted Tracks are True Top K
  Tracks, 0 if not. Ignoring order. The calculation:
 𝐼[{𝑇𝑟𝑢𝑒 𝑇𝑜𝑝−𝑘}={𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝−𝐾}]

## Final Aggregation of Clustered Results for 30-Track Sets

This part was executed in the jupyter notebook: *"Aggregate Clustered Results for 30
Track Sampling.ipynb"*

**Required code files:**

run_algorithm_adjusted.py, testing_u_top_k.py ,
Ranking_in_RS_with_Uncertain_Scores folder - Described previously, used to
provide algorithm results.

**Input resource files:**

1. df_{number}.csv - exists for each cluster from 0 to 4. Prepared in previous
  notebook. Contains predicted rank probability distribution and metadata for a
    specific cluster, used as algorithm input.
2. original_data.csv - full dataset of user-track interactions before filtering or
  encoding.

**Output resource files:**

1. agg_sampled_results_5.csv - contains the full aggregated results from all
  1000 samples per cluster, including selected tracks and scores for each
    method.
2. top_30_tracks_per_cluster.csv - lists the final top 30 tracks for each cluster,
  ranked by their average total score across all samples.

We moved to prepare the final evaluation datasets for the demo by generating pre-
filtered track subsets of size 30 for each cluster.

This filtering was done to align the evaluation data with the demo’s intended
comparison scale, ensure the scoring methods remain computationally feasible,
match the real usage conditions in which the algorithm will be tested, and maintain
consistency across different sampling runs.

We started to prepare the final evaluation data for the demo by first sampling 1000
times per cluster from the filtered distribution data frames prepared beforehand. For
each method (Ordered List, Relevant Set, and Perfect Precision) the sampled tracks
were ranked and scored, with both the track names and IDs stored. Alongside these,
each sample also included the list of available tracks from which the methods made
their selections.

We aggregated the combined 1000 samples per cluster into a single data frame,
adding a total score for each sample by summing the scores from all three methods.
For each cluster, tracks were grouped by their ID, and their appearance across all
samples were counted while also calculating the average of their total scores. Tracks
were then ranked within each cluster by this average, and the top 30 were selected
to form the final evaluation sets for the demo.

## Evaluate Sample Scores

this part was executed in the jupyter notebook *" Evaluate Sample Scores.ipynb"*

**Required Code files:**

1. choice_iterable.py - generates all unique index combinations (without
  replacement) for a given pool and subset size, used to iterate systematically
    over samples.
2. run_algorithm_adjusted.py, testing_u_top_k.py ,
  Ranking_in_RS_with_Uncertain_Scores folder - Described previously, used to
    provide algorithm results.

**Input resource files:**

1. df_{number}.csv - exists for each cluster from 0 to 4. Includes predicted rank
  probability distribution and metadata for a specific cluster, used as algorithm
    input.
2. original_data.csv - full dataset of user-track interactions before filtering or
  encoding.
3. top_30_tracks_per_cluster.csv - true Top-30 tracks for each cluster, ranked by
  play count.
4. top_15_tracks_per_cluster.csv - true Top-15 tracks for each cluster, ranked by
  play count. Prepared out of top_30_tracks_per_cluster.csv

**Output resource files:**

1. scores_15_exact.csv - evaluation scores for all samples when selecting from
  15 tracks, computed using the full algorithm.
2. scores_30_approximate.csv - evaluation scores for all samples when
  selecting from 30 tracks, computed using the faster approximation.

In the demo, the user is competing with the algorithm ranking from a different subset
of 5 tracks each time.

We wanted to see how the algorithm’s scores change when applied to different
sampled subsets of the data, to better understand its robustness and variability. This
sampling-based evaluation shows the expected distribution of the algorithm's score
in the demo.

To see if there's a benefit for smaller tracks set size, we took the top half of the 30
true top tracks - 15 tracks. However, by the end of the evaluation we decided to stay
with the 30 tracks set.

The steps we took are the following: iterating over every possible sampling option,
running the algorithm (in case of choice from 15 tracks) or approximation (in the case
of choice from 30 tracks) on each sample, computing the evaluation scores, and
aggregating the results.

We created a module named choice_iterable.py. This module provides the
mechanism for generating these samples. It defines a custom iterable that generates
all unique combinations of a given size from the pool of samples, without
replacement, and lists them in an increasing index order, providing the scores for
every unique subset.

The process then proceeds by taking each generated sample, running the full
algorithm methods for a selection size of 15 and a faster approximation for a size of

1. The approximation is almost always identical for small samples, and for the

Ordered List method it is the same. For each sample we calculate the precision
scores, and we aggregate them, giving a comprehensive view of score variability
across all possible subsets.

Histograms and descriptive statistics were generated for all clusters when sampling
from 30 tracks.

The aggregated results show that scores are generally high, with Ordered List and
Relevant Set consistently yielding high percentages. Perfect Precision displays a
more split distribution between perfect and zero scores, reflecting its stricter
evaluation criteria.

We also calculated the results for sampling from 15 tracks, which were similar
overall, albeit slightly better:

We also plotted the results for each cluster individually, here is an example for
cluster 2 when sampling from 30 tracks.

Overall, the plots and statistics indicate that the algorithm produces good results in
most samples.

## Results Analysis....................................................................................................

To verify that the 30 selected songs provided a representative coverage of each
cluster, we applied both **PCA** and **t-SNE** dimensionality reduction techniques to the
previously defined test sets. The selected songs were highlighted in a unique color
for visual inspection:

The resulting plots show that the chosen songs are well-distributed across the
feature space, indicating that they capture the diversity within each cluster. In some
cases, certain clusters contained only slightly more than 30 tracks in total; however,
for consistency, we standardized the selection to exactly 30 songs per cluster.

This part can be found in the jupyter notebook *"result_analysis"*.