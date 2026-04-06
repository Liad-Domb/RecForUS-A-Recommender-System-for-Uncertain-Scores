# User Guide - Interactive Demo System

# for Rank-Based Recommender

# Systems with Uncertain Scores.

## Table of Contents:

- Project Background
- Welcome Page
- User vs. Algorithm – The Recommendation Challenge
- Prepare for Song Rating
- Song Rating – Express Your Taste
- Meet Your Match – Discover Your Musical Persona
- Get to Know Your Persona – Song Familiarity Check
- Explore Their Favorites – Song Familiarity Interaction
- Choose Your Challenge – Recommendation Task Selection
- Ordered List
- Relevant Set
- Perfect Precision
- Results – Compare Your Picks to the Algorithm
- Final Screen – Thank You and Further Exploration

## Project Background

The ReqForUS project was developed as an interactive demo system to
complement and showcase the research conducted by Coral Scharf under the
supervision of Prof. Avi Gal, titled "A Rank-Based Approach to Recommender
System’s Top-K Queries with Uncertain Scores." The research proposes a
novel probabilistic ranking algorithm-RankDist-for generating accurate
recommendations under uncertainty.
Our goal was to transform this algorithmic insight into a tangible and engaging
experience that could be presented at academic conferences. The interactive
demo allows users to enter a personalized journey through song
recommendations, classify into musical personas, and challenge the system
by curating their own recommendations for virtual characters. The system
then compares user-generated playlists to algorithm-generated ones,
providing an intuitive visualization of how well the RankDist algorithm aligns
with human decision-making.
The demo was designed to be mobile-friendly and fully accessible via web
browser, enabling real-time participation directly from users' smartphones by
scanning a QR code at Coral’s research booth. This format bridges the gap
between theoretical research and practical understanding, allowing a wide
audience to interact with and explore the research through a playful, data-
driven experience.

This user guide provides detailed instructions on how to navigate and use the
RecForUs interactive demo system - a personalized music recommendation
experience based on rank-based algorithms and user personas. The platform
allows users to rate songs, discover their musical persona, create a playlist for
a virtual user, and compare their recommendation with the system's
algorithmic suggestion. This guide covers each step of the user journey, from
accessing the platform to interacting with the recommendation engine,
understanding the personas, and exploring how algorithmic uncertainty plays
a role in decision-making.

An overview of the platform's pages and features with a detailed user journey
through all aspects of the site is as follows:

## Welcome Page

The welcome page is the first screen users encounter upon entering the
RecForUs platform. It provides an inviting introduction to the personalized
music recommendation experience and sets expectations for the journey
ahead. Users are informed that the entire demo takes approximately 8– 10
minutes to complete. At the center of the screen, a visually engaging button
labeled “Start Your Musical Adventure” encourages users to begin their
interaction; clicking it initiates the demo and directs them to the first interactive
stage, where they begin rating songs. The page design incorporates musical
notes and a cosmic background to evoke a sense of exploration and
creativity. At the bottom of the screen, a short legal disclaimer clarifies that all
music content is played through Spotify’s official embed feature and is used
strictly for educational and research demonstration purposes, with full respect
for the rights of the original content holders.

## User vs. Algorithm – The Recommendation Challenge

```
The second page introduces users to the core challenge of the RecForUs
demo by posing a playful question: “Think you can recommend better than
the RankDist algorithm?” This prompt sets the stage for the upcoming
interaction, where participants are invited to take on the role of a
recommender and build a personalized playlist. The page briefly explains
that the user’s selections will later be compared to those of RankDist, the
algorithm driving the system’s recommendations. At the center of the
screen, a “Next” button encourages users to continue their journey into the
interactive experience. The visual layout continues the space and music-
themed design, reinforcing the idea of discovery, while a human–robot
icon subtly represents the upcoming comparison between human intuition
```

```
and algorithmic logic.
```

## Prepare for Song Rating

```
On this screen, users are introduced to the first interactive task: rating
songs to establish their musical preferences. The page explains that the
demo will begin by learning the user's taste, using a simple “like or dislike”
mechanism. As songs are played in the next stage, users will be asked to
tap the button if they like the track, or the button if it's not to their
liking. This process helps the system build a quick profile of the user's
musical style, which will later be used to match them with a relevant
persona. To proceed to the actual rating interface, users tap the central
“Let’s Go!” button. This step is essential, as it sets the foundation for all
future recommendations and comparisons throughout the demo.
```

## Song Rating – Express Your Taste

```
In this stage, users begin the core interaction of the demo: listening to a
series of ten songs and expressing their musical preferences using a
simple like/dislike interface. At the top of the screen, a progress indicator
displays the current step in the rating sequence (e.g., 1/10), helping users
track how many songs remain. In the center of the screen, each song is
presented through Spotify’s embedded player, showing the title, artist, and
a play button to start the music. Below, users can indicate whether they
liked the song by clicking the green button or disliked it by selecting the
red button. This feedback is collected to form a taste profile, which will
later be used to match the user with a relevant musical persona. This
layout and interaction will repeat for a total of ten different songs before
proceeding to the next stage.
```

## Meet Your Match – Discover Your Musical Persona

```
At this stage, users are introduced to their assigned virtual persona based
on the musical preferences they expressed during the song rating phase.
The screen displays the persona’s name, photo, and a short friendly
message indicating that both share a similar vibe. This step helps
personalize the experience and creates a sense of connection between
the user and the character they’ll now be recommending songs for. The
system selects a persona using a behind-the-scenes classification
process, mapping the user’s preferences to a representative music taste
profile. To proceed, users simply click the “Next” button to begin the
recommendation phase, where they’ll build a playlist specifically tailored for their new match.
```

```

```

## Get to Know Your Persona – Song Familiarity Check

```
In this step, users are asked to explore the musical taste of the persona
they were matched with by listening to a selection of that persona’s
favorite songs. For each track, users are prompted to indicate whether
they recognize it or not, by tapping the button for songs they know, or
the button if the song is unfamiliar. This familiarity check helps users
better understand the persona's vibe and will assist them in making more
accurate song recommendations in the next phase.
To begin the interaction, users tap the central “Let’s Go!” button and move
into the next series of responses. This phase is not about liking or
disliking, but about awareness and musical overlap - a step designed to
support the user-as-recommender role.
```

## Explore Their Favorites – Song Familiarity Interaction

```
In this stage, users listen to a selection of songs favored by the persona
they were matched with. For each song, the user is asked to indicate
whether they are familiar with it or not, by choosing between the green
“Know ” button or the red “Don’t Know ” button. The track is
displayed through an embedded Spotify player, showing the song title and
artist, along with a play button to sample the audio. This process repeats
until the user has identified at least three songs they recognize.
Recognizing songs from the persona’s favorites helps the system gauge
shared musical understanding and prepares the user for making
meaningful recommendations later.
```

## Choose Your Challenge – Recommendation Task Selection

```
Now that users are familiar with their assigned persona’s musical
preferences, they are invited to take on the role of a recommender and
select the type of recommendation challenge they wish to complete. The
interface offers three distinct tasks: Relevant Set, where users choose the
top 3 songs without caring about order; Ordered List, where the top 3 must
be placed in exact order (1st, 2nd, 3rd); and Perfect Precision, a stricter
task where only the exact top 3 songs in the exact order are accepted -
any mistake disqualifies the recommendation. Each task is presented as a
large interactive button, allowing users to choose the level of difficulty and
precision they are comfortable with. This selection shapes the way their
playlist will later be evaluated against the algorithm's output.
```

## Ordered List

If the user selected the Ordered List task in the previous step, this screen
will appear to guide them through the recommendation process. In this
task, users are asked to act as music recommenders by selecting the top
3 songs they would suggest to their assigned persona, based on what
they’ve learned about that persona’s musical taste. The key requirement

here is to place the songs in a specific order: first place , second place

, and third place. Each selection is made via a dropdown menu, and
users can preview any of the available songs using the “Listen to” buttons
located at the bottom of the screen. This allows them to make informed
choices before submitting their ranked list. Once all three songs are
chosen, users click the purple “Confirm” button to finalize their
recommendation. The ordered list they submit will later be evaluated and
compared directly to the algorithm’s prediction for the same persona.

## Relevant Set

If the user selected the Relevant Set task in the previous screen, this
interface is shown. In this task, the user is asked to recommend three
songs for their assigned persona - but unlike the Ordered List, the order of
selection does not matter. Users simply choose the three songs they

believe best match the persona’s taste, based on what they’ve learned
from previous steps. A dropdown menu is used to select each song, and
preview buttons are provided at the bottom of the screen to help the user
listen to the available options before making a choice. Once three songs
are selected, the user clicks the “Confirm” button to proceed. The system
will then compare the chosen set with the top-ranked songs generated by
the recommendation algorithm, regardless of order.

## Perfect Precision

If the user selected the Perfect Precision task, this screen appears to
guide them through making their most challenging recommendation. In this
task, users must select the exact three songs that match the persona’s top

preferences in the exact correct order: first , second , and third.
Unlike the Ordered List task, there is no tolerance for mistakes - even a
single incorrect song or incorrect position results in a failed
recommendation. Users use dropdown menus to select their three ranked
songs and can listen to any of the options using the embedded preview
buttons at the bottom of the screen. After carefully making their choices,
users click the “Confirm” button to lock in their recommendation and
proceed to the results comparison. This task is designed to test the user’s
precision and deep understanding of the persona’s musical taste.

## Results – Compare Your Picks to the Algorithm

At the final stage of the demo, users are presented with a side-by-side
comparison of their recommended songs versus the selections made by
the system’s algorithm, RankDist, alongside the persona’s true top
preferences. The comparison is displayed in a three-column table showing
the user’s picks, the algorithm’s output, and the actual preferences of the
virtual persona. The scoring system reflects the type of task the user
previously selected:

- In Relevant Set, accuracy is measured based on overlap between the
chosen and true songs (regardless of order).
- In Ordered List, the system checks whether the selected songs match
the correct order.
- In Perfect Precision, a binary score is used - only a perfect full match
counts as success.
Beneath the table, users see their score and the algorithm’s score, along
with a short message declaring whether they won, tied, or lost. This
provides a clear and engaging evaluation of how well human intuition
performed compared to the algorithm’s prediction - often revealing
surprising alignment or subtle differences in musical reasoning.

## Final Screen – Thank You and Further Exploration

At the conclusion of the demo, users are greeted with a celebratory
message thanking them for their participation. This final screen reinforces
the interactive nature of the experience and invites users to continue
exploring the academic foundation behind the system. A clearly visible
“Download paper (PDF)” button allows interested users to access the
research publication that details the RankDist algorithm - the core engine
behind the recommendations. This screen serves as a graceful exit point
for the session, while also offering a bridge into deeper understanding for
those curious about the theoretical aspects behind the demo.