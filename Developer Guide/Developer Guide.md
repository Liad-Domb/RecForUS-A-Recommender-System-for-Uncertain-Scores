# Developer Guide - Interactive Demo

# System for Rank-Based

# Recommender Systems with Uncertain

# Scores.


## Table of Contents:

   - Introduction
      - Description Of the Algorithm and Utilization for the Demo
      - RankDist Algorithm:
      - Calculating the results for the demo
      - Preparing Data for the Demo
      - Calculating the accuracy
- Description and Explanation of the Demo Files
      - Welcome.py
      - Opening.py
      - user_classification_intro.py
      - User_classification.py
      - Persona_reveal.py
      - Classification_functions.py
      - Know_the_persona_intro.py
      - Know_the_persona.py
      - Method_choose.py
      - Relevant_set_choose.py
      - ordered_list_choose.py
      - Perfect_precision_choose.py
      - Relevant_set_compare_recommendations.py
      - Ordered_list_compare_recommendations.py
      - Perfect_precision_compare_recommendations.py
      - Thank_you.py
      - Other_functions.py
      - alg_results
      - csv_files
      - Personas_images
      - Other images
- Main Technologies
      - Streamlit :
      - Azure Virtual Machine :
      - Docker Container :
      - Spotify:
- References


### Introduction

This document provides a detailed overview of our project's structure,
algorithms, and key technologies, laying out the groundwork for future
development and maintenance. It includes a clear explanation of the algorithm
we've utilized for the demo, along with the production of data, as well as a
description of the demo application's code & resource files and the logic
behind them. Additionally, the guide outlines the main technologies we used.
The goal here is to ensure that anyone who picks up the project can easily
understand the project’s structure and mechanisms, make changes smoothly
and keep things running.

#### Description Of the Algorithm and Utilization for the Demo

To provide the results for the demo, we needed to utilize the RankDist
algorithm, implement tailored procedures for generating the output sets,
prepare the data in a format suitable for the demo, and calculate the resulting
scores.

For this procedure, we used the following code files:

1. Ranking_in_RS_with_Uncertain_Scores folder - a cloned repository
    that contains the implementation of RankDist [1] (This folder is located
    inside the ZIP file Ranking_in_RS_with_Uncertain_Scores).
2. run_algorithm_adjusted.py - Calls the RankDist algorithm, creates the
    results for the 3 methods used in the demo (This file is located inside
    the ZIP file Ranking_in_RS_with_Uncertain_Scores).
3. testing_u_top_k.py - Calculates the results for the Perfect Precision
    method (This file is located inside the ZIP file
    Ranking_in_RS_with_Uncertain_Scores).
4. Create Results.ipynb - Creates cluster result files in a format fitting for
    the demo (This file is located inside the ZIP file Developement_files).

We also used the following resource files:

1. df_{number}.csv - 5 csv files (df_0.csv to df_4.csv) containing the track
    id, distribution vector and true rank for each track (These files are
    located in the folder clusters inside the zip file Developement_files).
2. top_30_tracks_per_cluster.csv - containing the chosen tracks for the
    demo, containing 30 tracks per each cluster (This file is located inside
    the ZIP file Developement_files).
3. original_data.csv - a file contains all additional data such as track
    name, artist name and spotify url for each track (This file is located
    inside the ZIP file Developement_files).


The output files (provided also in demo's files) are:

1. cluster_{number}.csv - 5 csv files, each contains the results data in a
    custom format (These files are located in the folder alg_results inside
    the zip file Developement_files).

#### RankDist Algorithm:

The RankDist algorithm was introduced in the article "A Rank-Based
Approach to Recommender System’s Top-K Queries with Uncertain Scores"
by Coral Scharf.

The RankDist algorithm computes the probability that each item appears in
the top-K by systematically combining partial ranking probabilities. It iterates
through possible item orderings, updating the likelihood of each rank position
using dynamic programming to efficiently account for all possible score
outcomes without enumerating them explicitly.

Algorithm Pseudo (without tie breaking)

**Usage in project:**

We are using the implementation of the algorithm provided by the author in
the GitHub repository [1]. We use the random tie breaking version of
RankDist.

#### Calculating the results for the demo

**(** run_algorithm_adjusted.py, testing_u_top_k.py) **:**


The input for the calculation is a set of ranking distributions, represented as
probability vectors, for a selected subset of tracks.

For the demo, given N tracks, we want to choose the Top-K tracks per each
method.

We calculated the results for the following methods:

**Relevant Set** - Estimates, for every possible subset of K tracks, the
probability that it is exactly the true top‑K according to the ranking
distributions. Using the RankDist dynamic programming output, it sums the
log‑probabilities for all positions up to K and selects the subset with the
highest overall likelihood.

**Ordered List** - Calculates the expected score for each track by multiplying its
rank‑probability vector by the corresponding rank values and summing. The K
tracks with the highest expected scores are chosen, preserving their order in
the result.

**Perfect Precision** - Considers all possible “worlds” (combinations of track
scores) and their probabilities under the assumption of independence
between tracks. In each world, the top‑K set is identified, with ties at the cutoff
either skipped or resolved. We use the precise calculation for our demo, but if
the number of tracks is large this calculation would take impractically long
time, thus a climb‑based approximation can be applied - starting from a
candidate set, swapping tracks to improve probability until no further gains are
possible.

The output of each method calculation is a list of indexes of the chosen Top-K
tracks. For Relevant Set & Perfect Precision the order doesn't matter, for
Ordered List method - it does.

#### Preparing Data for the Demo

**(** Results.ipynb, run_algorithm_adjusted.py) **:**

We began by preparing each cluster’s prediction data so it could be fed
directly into the selection methods. This preparation involved organizing the
probability information for every track into a consistent structure.

Next, we performed several sampling rounds within each cluster and applied
the three selection methods - Relevant Set, Ordered List, and Perfect
Precision, using the prepared probability data. Each method produced its own
Top- _K_ selection.

From the raw outputs, we identified the tracks in each subset and the Top- _K_
tracks selected by each method.


Finally, we formatted the results for presentation. The outputs from all
sampling rounds were arranged in the demo’s side-by-side comparison
layout, ensuring each track appeared with its correct label. By the end, the
data was shaped precisely to fit the format expected by the demo’s code.

We save the result as "cluster_{number}.csv" in the demo's "alg_results"
folder.

Snippet from cluster_0.csv:

#### Calculating the accuracy

**(** Results.ipynb) **:**

Each method has its own way of calculating accuracy. For a given subset of _N_
tracks, we determine the true Top- _K_ tracks by ranking them according to the
total play count from users in the cluster. Each method supplies its own
predicted Top- _K_ tracks, and we apply the following calculations to evaluate
them:

**Relevant Set** - We calculate the percentage of true Top- _K_ tracks that also
appear in the predicted Top- _K_ , ignoring order. The calculation:

```
{𝑇𝑟𝑢𝑒 𝑇𝑜𝑝−𝐾} ∩ {𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝 𝐾}
𝐾
```
**Ordered List** - By normalized DCG. We used the DCG method from the
article, which assigns higher value to correctly ranked tracks near the top of
the list, with the value decreasing as the position goes down. We then
Normalized the DCG by dividing the score of the predicted list by the ideal
DCG score, the score obtained if all tracks were in perfect order.

The calculation:

```
∑𝐾𝑖= 1 𝑔(𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑log (𝑖+^ 𝑇𝑜𝑝 1 )−𝐾𝑖)
```
∑𝐾𝑖= (^1) log𝐾+ (𝑖^1 +− 1 𝑖)


Where g(𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝−𝐾𝑖) ∶= If True Rank <= K then: K + 1 - True Rank.
Else: 0.

**Perfect Precision** - A binary score, 1 if all Predicted Tracks are True Top K
Tracks, 0 if not. Ignoring order. The calculation:

```
𝐼[{𝑇𝑟𝑢𝑒 𝑇𝑜𝑝−𝑘}={𝑃𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑇𝑜𝑝−𝐾}]
```
## Description and Explanation of the Demo Files

All the demo pages are Python files created using Streamlit (except for the file
classification_functions.py). Every page in the demo was designed and built to
provide an optimal user experience. While it was designed under the
assumption that users would access it during the conference by scanning a
QR code with their phones, it is also fully adapted for use on computers. The
demo is suitable for both mobile phones, with a mobile-oriented layout, and
for computers, with a desktop-oriented layout

To ensure the demo is accessible, engaging, and pleasant to use, we invested
significant effort in designing the user experience. Throughout the
development process, we repeatedly had people test the demo, and based on
their feedback, we made ongoing improvements. Our goal was to create an
interface that feels like a small game - colorful, lively, and dynamic,
encouraging interaction and creating a sense of lightness.

Additionally, we adapted and tested the visual design of the demo across
major browsers (Chrome, Safari, Edge) and on phone screens of various
sizes. Sometimes, when opening a link via a QR code, the demo may open in
a computer-oriented view instead of a mobile-optimized view due to the
browser settings on the user’s phone. This behavior depends on the specific
browser settings on each device and is therefore beyond our control. In such
cases, users can easily change their browser settings to display the demo in
mobile view. During the conference, staff will be available to assist and guide
users on how to do this (When using the demo on a mobile phone, the
desktop site should be unchecked in the browser settings).

A description of all the Python files included in the demo files (for
convenience, the explanations are organized according to the order in which
they appear in the demo pipeline):

#### Welcome.py

The first page displays when a user enters the demo.


- This file serves as the entry point to the demo and is executed using
    the command: _streamlit run Welcome.py_
- The file also manages the display of all the demo pages by tracking the
    current state in st.session_state.page. Whenever this session state
    changes, the app conditionally renders the corresponding page based
    on the updated state value.

#### Opening.py

The opening screen that presents an introductory explanation of the demo.

- This page provides an overview of what the user can expect in the
    demo. It helps set the tone by introducing the main theme: a
    competition between music recommendations made by the RankDist
    algorithm (which is based on data) and those made by the user based
    on human intuition.
- Our goal in designing this screen was to give background to the
    demo’s process and create a sense of curiosity and challenge. To
    support this, we added a custom image (created using ChatGPT)
    showing a human facing a robot, with the caption “RankDist.”.

#### user_classification_intro.py

A page with instructions for the first part of the demo - the song rating task
(which takes place on the next page).

- The content of this file consists of short and clear instructions for the
    part where the user needs to rate the presented songs (like/dislike).
    The entire content is displayed in a colorful design, with movement and
    color emphasis on key parts of the instructions, to direct the user’s
    cognitive attention. This ensures that even if the user skims the text (as
    sometimes happens), they will still understand the important points.
- The instruction text is displayed with a typewriter effect. The
    implementation of this effect supports HTML text with tags using logic
    that preserves whole tags during the typing animation, so that
    formatting (bold, colors, fonts, etc.) remains intact throughout the
    animation.
- Additionally, throughout the rest of the demo, there is a progress bar at
    the top of the screen. It shows all the stages of the demo, highlights the
    current step, and marks the stages the user has already completed.
    This helps users clearly understand the pipeline of the demo and their
    current stage in the process at any given moment.


#### User_classification.py

The first part of the demo, where the user listens to songs and rates them.

- The user listens to 10 songs and selects whether they liked each one
    by clicking a button. This builds a musical profile that reflects the user's
    taste and will later be used to classify them into a matching persona.
- Using the function sample_unique_tracks_per_cluster() from the file
    classification_functions.py, 10 songs are randomly selected (from the
    file songs_for_classification.csv). This ensures that each user receives
    a unique experience in the demo with a different list of 10 songs. It also
    guarantees that each set of songs can represent all the clusters
    (personas) defined during the data research phase. As such, the
    selected list includes a balanced mix of musical clusters, ensuring that
    each of the 5 clusters we created is represented by 2-3 songs out of
    the 10 shown to the user.
- Songs are played using Spotify’s embed code. After reading about
    copyright laws in the music industry, we realized that using downloaded
    images and MP3 files in a demo intended for public presentations
    might raise copyright issues. To avoid this, we found that songs can be
    played through Spotify’s embed code, which is provided for every track
    on their platform. Since Spotify handles licensing and royalties with
    creators, streaming songs and displaying their images through Spotify's
    interface poses no copyright concerns.
- JavaScript was used within Streamlit to embed the iframe in a
    controlled way, including fallback logic for reloads and a custom
    loading spinner.
- Spotify provides a preview of about 30 seconds for each song. Since
    we wanted the demo to be as brief as possible, our intention was to
    play these previews. However, this is not always possible. In some
    cases, depending on the user’s browser settings or whether they are
    logged into their Spotify account in the browser, the full song may be
    played. Regardless, this does not affect the user experience because
    users can rate a song even if they have listened to only a short part of
    it.
- While the songs are embedded through Spotify’s embed code,
    occasional issues may occur during loading, such as “page not found”
    errors due to temporary server-side problems on Spotify’s end (e.g.,
    sudden traffic spikes). These are known issues when using Spotify’s
    embed code, and although they happen rarely (around 1 in 300 track
    loads), we cannot allow a scenario where a song fails to load in the
    demo. Since we have no control over Spotify’s player streaming
    behavior, we addressed this by adding a small refresh button within the
    iframe that reloads the song if it fails to load properly. Additionally, if
    more than 4 seconds pass without any response from Spotify, the user


```
sees a custom error message with a "try again" button that reloads the
song. This ensures that regardless of any communication or data
transfer issues with Spotify, the user can always reload the song, listen
to it, and rate it.
```
#### Persona_reveal.py

A page where the persona that was classified for the user their musical taste
is revealed.

- The user is classified into one of five personas (David, Sophia, Emma,
    Thomas, Olivia) that we created for the demo during data research,
    based on the user’s choices in the previous part of the demo. This
    helps the user to connect with the persona's musical taste and
    recommend songs to them. (If someone who knows nothing about jazz
    is assigned to a jazz enthusiast persona, making good
    recommendations will be difficult).
- The classification is done using the function
    classify_user_by_preferences from the classification_functions.py. It
    receives the user's choices (like/dislike) from the previous section and,
    using the weightings in the file songs_for_classification.csv, returns the
    persona whose musical taste best aligns with the user’s preferences.
- The page displays the name of the selected persona along with their
    image. All persona images were generated using ChatGPT in order to
    create realistic representations of people without using photos of real
    individuals.

#### Classification_functions.py

This file contains two main functions that are essential to the classification
process of matching a user to a persona.

1. sample_unique_tracks_per_cluster - This function receives as input a
    pandas table containing all the songs from the file
    songs_for_classification.csv, the relevant column names in that table,
    and the number "n" of songs to sample from each cluster (all
    parameters except the table have default values). The function returns
    a pandas DataFrame containing all the selected songs. The songs are
    selected randomly in a way that ensures diversity: no repeated songs,
    no repeated artists and exactly n songs from each cluster. By default,
    n=2 and there are 5 clusters, meaning the output is a list of 10 songs.
2. classify_user_by_preferences - This function receives as input a
    pandas table containing the user’s choices (like/dislike) for each of the
    10 songs that were randomly selected by the function
    sample_unique_tracks_per_cluster, and the relevant column names. It


```
returns the number of the selected cluster (a number from 0 to 4) and
the score that this cluster received. In the file
songs_for_classification.csv, each song is associated with a set of
weights we created during the data research process. These weights
are stored in an array of size 5, where each persona has a weight that
represents how well the song fits them. For the classification, we start
with an array of size 5 filled with zeros. Each number in the array
represents a persona's score. If the user selected “like” for a specific
song, the song's weights are added to the array. If the user selected
“dislike,” the weights are subtracted from the array. Finally, the persona
corresponding to the highest score in the array is selected for the user.
```
#### Know_the_persona_intro.py

A page with instructions for the second part of the demo - getting to know the
persona's musical taste.

- The content of this file consists of short and clear instructions for the
    part where the user listens to songs that the persona likes in order to
    better understand their musical taste, so the user can later recommend
    songs to that persona more effectively. For each song, the user must
    indicate whether they know it or not.
- The design of this page closely matches that of the
    user_classification_intro page, including exactly the same animations,
    typewriter effect, colors, and page structure. This was done to maintain
    visual consistency between the two instruction stages and to create a
    cohesive design language.

#### Know_the_persona.py

The second part of the demo where the user listens to songs that the persona
they were assigned likes and indicates whether they know them or not.

- The user listens to 5 songs that the selected persona likes and selects
    for each whether they know it or not by clicking a button.
- The design of this page is similar and parallel to the design of the
    user_classification page, including exactly the same colors, sizes, and
    page structure. This was done to maintain visual consistency between
    the two stages where the user listens to songs. Additionally, all Spotify
    embed code usage is done here in the same way as in the
    user_classification file.
- The songs that are shown in this part represent the musical
    preferences and taste of the persona. These songs are stored in the
    file personas_songs.csv.


- The know/don't know selection doesn't directly impact the demo
    pipeline but encourages users to focus their attention on actively
    listening to each song rather than just clicking "Next." This cognitive
    engagement helps users understand better the persona's musical
    taste.
- To keep the demo as short as possible, we decided that if the user
    recognizes at least 3 out of the 5 songs that the persona likes, they
    already know the persona’s musical taste well enough and are ready to
    proceed to the recommendation part, even if they haven’t listened to all
    five songs. Therefore, if the user clicks “know” three times, they
    immediately move to the next part of the demo.

#### Method_choose.py

A page where the user chooses which of the three recommendation methods
they prefer to base their song recommendation on.

- According to the original paper on which the demo is based, there are
    three recommendation tasks that the RankDist algorithm performs with
    good results. The user is asked to choose the type of task they prefer
    from among these three methods (recommendation ignoring order,
    recommendation considering order, and precise selection of the top 3
    songs from a list with binary scores).
- To ensure that even users unfamiliar with the three tasks understand
    each one, we added a brief explanation for each method.

#### Relevant_set_choose.py

The third part of the demo where the user chooses which songs to
recommend to the persona, according to the Relevant Set task.

- The user must recommend exactly 3 songs to the persona from a list of
    5 songs. The selection is made without regard to order, according to
    the Relevant Set task as previously defined.
- The goal is to understand which songs from the list the user perceives
    as best suited for the persona, based on what they already know about
    the persona’s musical taste.
- At the top of the screen, all the selectable songs are displayed via a
    multiselect dropdown. At the bottom, the user can listen to any of the
    songs in the list using Spotify (the Spotify integration was built similarly
    to user_classification.py and know_the_persona.py, but with a player
    size adjusted to better fit this page’s design).
- To create a unique experience every time someone uses the demo, the
    list of 5 songs from which the user chooses is not fixed. In csv files


```
located in the alg_results folder, we created for each persona a list of
50 sets of 5 songs. Each time the demo runs, a random set is selected.
```
- If the user does not select exactly 3 songs and clicks the confirm
    button, an error message is displayed

#### ordered_list_choose.py

The third part of the demo where the user chooses which songs to
recommend to the persona, according to the Ordered List task.

- The user must recommend exactly 3 songs to the persona from a list of
    5 songs. The selection is made with regard to order (i.e., the user ranks
    the songs for the first, second and third place), according to the
    Ordered List task as previously defined.
- Most of the page design, page structure, and Spotify implementation
    are similar to the relevant_set_choose page, but because this is an
    ordered selection, the choice is made using three selectboxes - one for
    each position.
- Each selectbox starts with an option labeled "Select the song for
    {number} place" which serves as a placeholder. After clicking confirm,
    the system checks to prevent this placeholder from being treated as a
    valid choice.
- In addition to the error message on the relevant_set_choose page, if
    the user selects the same song for two different positions, clicking
    confirm will display an error message.

#### Perfect_precision_choose.py

The third part of the demo where the user chooses which songs to
recommend to the persona, according to the Perfect Precision task.

- The user must recommend exactly 3 songs to the persona from a list of
    5 songs. The selection is made without regard to order, according to
    the Perfect Precision task as previously defined. The user’s goal is to
    recommend the perfect list of 3 songs for the persona (unlike the
    relevant set method where partial success can receive a score, here
    the user receives a score of 1 only if they select exactly the 3 best
    matching songs, otherwise the score is 0).
- Almost all of the page design, page structure, and Spotify
    implementation are similar to the relevant_set_choose page. The only
    difference is the text at the top of the page that shows the
    recommendation instructions.


#### Relevant_set_compare_recommendations.py

The page where the user's recommendations are compared to the algorithm’s
recommendations to evaluate who was closer to the persona's true
preferences (based on the Relevant Set method).

- The comparison table includes 3 columns - the user's selections, the
    algorithm's results based on RankDist, and the persona’s true
    preferences.
- The table is built using custom HTML (not st.dataframe) to allow better
    control over the table's design.
- The user’s and the algorithm’s score are calculated using accuracy.
    Based on the score, it is determined whether the user won, the
    algorithm won, or there was a tie, and a corresponding win message is
    displayed.

#### Ordered_list_compare_recommendations.py

The page where the user's recommendations are compared to the algorithm’s
recommendations to evaluate who was closer to the persona's true
preferences (based on the Ordered List method).

- The table and overall page design are visually similar to the
    relevant_set_compare_recommendations page, to ensure visual
    consistency in the demo. The only difference is that because this task
    involves order, a fourth column indicating the ranking position was
    added.
- The user’s and the algorithm’s scores are calculated using nDCG.
    According to the original paper, the algorithm maximizes DCG, but we
    wanted the score to be in a range between 0 and 1 for ease of use, so
    we used normalized DCG. Based on the score, it is determined
    whether the user won, the algorithm won, or there was a tie, and a
    corresponding win message is displayed.

#### Perfect_precision_compare_recommendations.py

The page where the user's recommendations are compared to the algorithm’s
recommendations to evaluate who was closer to the persona's true
preferences (based on the Perfect Precision method).

- The table and overall page design are almost identical to those of the
    relevant_set_compare_recommendations page, to ensure visual
    consistency in the demo.


- The user’s and the algorithm’s score are calculated using a binary
    value based on full correctness. That is, if the user selects exactly the
    correct list with no mistakes, they receive a score of 1, otherwise, the
    score is 0 (this method is considered particularly difficult due to the
    requirement to perfectly identify the correct list without any error).
    Based on the score, it is determined whether the user won, the
    algorithm won, or there was a tie, and a corresponding win message is
    displayed.

#### Thank_you.py

The final page of the demo.

- A closing message is shown to the user, summarizing the experience,
    thanking them for participating in the demo, and inviting them to
    explore the research context through a link to the academic paper
    published in ACM, where RankDist was presented.
- The page is styled to be celebratory, with a festive design and a
    confetti background.

#### Other_functions.py

A file containing functions used throughout the demo. To maintain efficiency
and avoid rewriting the same function more than once when not necessary, all
these functions were centralized in this file.

1. render_progress_bar(current_step, top_pad) - Renders a progress bar
    at the top of most demo pages, showing the process and the
    progression through demo steps.
2. set_background(image_file) - Sets a background image
3. get_base64_encoded_file(image_path) - Encodes an image file into a
    base64 string.
4. render_song(embed_ur, idx, height) - Renders a Spotify song in the
    section where the user needs to recommend songs to the persona.
    The song is displayed in an iframe with full styling and error-handling
    for failed loads.
5. read_random_subtable(file_path) - Randomly selects one subtable
    from a csv file which contains multiple tables separated by the tag
    "SET {number}".


A description of all the folders that appear in the demo files and the files they
contain:

#### alg_results

A folder containing csv files with song recommendation lists based on the
results of the RankDist algorithm.

- The folder includes five csv files - one for each cluster (persona),
    named cluster_{number}.csv. Each file contains 50 song sets, with
    each set containing the three recommendation methods available in
    the demo. For each method, a list of five songs is presented along with
    two additional columns: one showing the three recommended songs
    selected by the RankDist algorithm, and the other showing the three
    songs that are the persona’s true preferences from that list, as
    determined based on the data we used.
- Initially, we planned to run the RankDist algorithm in real time during
    the demo, using a randomly selected list of five songs from those
    processed during our data research. However, despite optimization
    efforts, our testing revealed that the algorithm's runtime would cause
    the user to wait for approximately 20 seconds, which is too long for an
    interactive demo at a conference. To solve this issue, we created 50
    song sets for each persona in advance, ran the algorithm on them, and
    saved both the recommendation results and the persona's true
    preferences. Using this approach, during the live demo, the app only
    needs to quickly retrieve data from the csv files in the alg_results
    folder.
- On each run of the demo, based on the assigned persona and selected
    method, one of the 50 possible sets is randomly selected for the user.
    We created 50 different song sets per persona to ensure each user has
    a unique experience and to allow re-use of the demo without repeating
    the exact same song list.

#### csv_files

A folder containing csv files used throughout the demo.

1. names.csv - During the data research process, we used numeric
    indices (0 - 4) to represent the personas (clusters). However, to
    enhance the user experience in the demo, we decided to assign each
    persona a unique name and corresponding pronouns (his/her, him/her)


```
so that the interaction would feel more personal and natural. (0 - David,
1 - Sophia, 2 - Emma, 3 - Thomas, 4 - Olivia). Throughout the entire
demo, the persona’s name and pronouns are used in all texts,
instructions, and screens. This creates a personal and emotional
connection. For example, if Persona 2 is selected during classification,
one of the demo sections might include the sentence: "Now that you
know Emma, you’re ready to recommend songs for her."
```
2. personas_songs.csv - For each persona, the file includes five songs
    that they like and that capture their vibe, along with a Spotify embed
    link for each song. This file is used in the second part of the demo,
    when the user is getting to know the persona’s musical taste and is
    shown the songs they like.
3. songs_for_classification.csv - This file contains 75 songs used in the
    first part of the demo for the classification task. For each song, there
    are columns describing its title, artist name, Spotify embed link, the
    clusters the song is relevant to, and a weight array of five numbers
    (one number for each cluster).
4. spotify_links_rec.csv - This file includes all songs that appear in the
    files inside the alg_results folder. For each song, it contains a Spotify
    embed link used to play the song. This file is used in the third part of
    the demo, where the user needs to recommend songs to the persona.

#### Personas_images

A folder containing five profile pictures of the personas - one for each
persona.

- In the **persona reveal** page, when the user is shown the persona they
    were classified to, their name and profile picture are displayed. The
    profile picture adds a visual layer that strengthens the user-persona
    connection and contributes to the overall demo experience.
- All profile pictures were created with the purpose of having illustrated
    realistic-looking people. To avoid using real individuals and to ensure
    visual consistency across all five images, the pictures were generated
    using ChatGPT.

#### Other images

A folder containing various images used in the demo. These include
backgrounds, a logo, disc-shaped buttons, and other images that enhance the
visual design and user experience of the demo.


_Additionally, there is a requirements.txt file that lists all the libraries and
packages required to run the demo properly._

## Main Technologies

#### Streamlit :

Streamlit is an open-source Python library that enables the creation of
websites and applications. Instead of relying on front-end frameworks, user
interfaces can be written directly in Python code.

To launch the demo, run the command " _streamlit run Welcome.py"_. This will
execute the Welcome.py file, which functions as the demo's welcome page
and also manages the navigation between the various pages.

We built the demo application using Streamlit, where all the code is written in
Python files. One of Streamlit’s key advantages is that although it is primarily
a Python framework, it allows embedding HTML, CSS, and JavaScript directly
within Python scripts using features like st.markdown and
st.components.v1.html. In our demo, we used HTML and CSS to define the
styling and layout of the interface, Python to implement most of the application
logic including state management and data handling, and embedded
JavaScript (via st.components.v1.html) to manage the dynamic loading and
error handling of the Spotify iframe player. By leveraging the strengths of each
language, we maintained clean and efficient code.

In Streamlit, any user interaction causes the entire script to rerun. To maintain
and update the user state properly and prevent the loss of data and
selections, we used the internal structure st.session_state, which enables
storing variables and information across page loads throughout the demo. For
example, we used st.session_state to store the current page name, the
selected persona, the list of songs, the chosen method, the user’s selections,
and more.

#### Azure Virtual Machine :

The demo is hosted on a Virtual Machine (VM) on Microsoft Azure. This VM
serves as the backend infrastructure for the demo. We utilized a pre-allocated
virtual machine provided by the Technion, which was already assigned to
Prof. Avi Gal. On this server, we configured and deployed a new dedicated
domain for the ReqForUS project. The application was successfully launched
on a secure cloud-based environment, ensuring stable, protected, and
scalable access to the interactive demo. This setup allows seamless
accessibility for users, including live demonstration during the conference.


#### Docker Container :

The entire demo is packaged into a Docker container. Docker allows us to
bundle the application along with all its dependencies (Python, Streamlit,
libraries, data files, etc.) into a single container image. This helps ensure that
the demo behaves consistently on the Azure VM regardless of system-level
differences. The container is automatically launched on VM startup, serving
the demo through a specified port. This approach streamlines setup,
minimizes configuration issues and enables easy updates or redeployment
when needed.

#### Spotify:

To allow users to recommend songs, it was important that they could listen to
them during the demo. To avoid copyright issues, we chose to use Spotify’s
official embedding feature - Spotify Embed, which enables songs to be played
directly within the demo page using an embedded player (iframe) streamed
from Spotify’s website. This approach does not require using the Spotify API,
simplifying integration and avoiding complex authorization processes.

The embedding was implemented by Inserting the Spotify embed code into an
iframe, which was integrated into the demo page via st.components.v1.html.
Using JavaScript, we developed a custom mechanism to enhance user
experience by including features such as a loading spinner displayed while
the song is buffering and an automatic fallback if the player fails to load.

Although these loading issues are relatively rare, occurring approximately
once in every 300 song loads, they can still disrupt the demo experience. To
prevent users from encountering a situation where a song fails to load entirely,
we incorporated a small refresh button within each iframe container that
enables manual reloading. Additionally, if a song does not load within 4
seconds, a custom error message appears with a “Try Again” button to retry
loading the song. This comprehensive approach ensures that users can
always listen to each song and provide their rating without interruption.

## References

1. https://github.com/authorAnonymousGit/Ranking-in-RS-with-Uncertain-
    Scores/blob/main/rank_dist.py


