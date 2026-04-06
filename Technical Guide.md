# Technical Guide - Interactive Demo

# System for Rank-Based Recommender

# Systems with Uncertain Scores.


## Table of Contents:

- 1. Prerequisites
- 2. Accessing the Server
- 3. Updating the Application
- 4. Running the Application Locally (Optional)
- 5. Ongoing Maintenance


**Our app is fully accessible via the following link:**
https://recforusdemo.dds.technion.ac.il/

**Technical Setup & Deployment Guide**
This guide provides detailed instructions for setting up, running, and maintaining the
ReqForUS system. The platform is hosted on a virtual machine on Microsoft Azure
and uses Docker for deployment. It includes a Python-based web application (e.g.,
Streamlit).

## 1. Prerequisites

Before getting started, ensure the following:

- **Access to the Azure VM** : You must have SSH access to the server hosting
    the ReqForUS project.
- **VPN Connection (if required)** : Access to certain Azure resources may
    require a Technion VPN connection.
- **GitHub Access** Contact the system maintainer (Lior Ganon -
    lior.ganon@campus.technion.ac.il) to request access to the **Demo_RankDist**
    repository :https://github.com/liorgan93/Demo_RankDist.git
- **Basic familiarity with Docker and Python** : Required for managing the
    application and scripts.

## 2. Accessing the Server

Use **PuTTY** or any SSH client to connect to the server:
**_incognitomatch.dds.technion.ac.il_**
The Password and the Username will be Provided by Vadim Derkach- Linux System
Admin - Data and Decision Sciences faculty.
For changes in the project’s files, Please use **WinSCP** to transfer or edit project files
directly after downloading the repository from GitHub.
The main project directory is Attached in the Final Submission and Already Delivered
to our Client ( Prof. Avi Gal)

## 3. Updating the Application

If you’ve made changes to any files (e.g., uploaded new versions via WinSCP),
follow these steps to apply them:
**a. Stop the currently running Docker container**
docker ps
docker stop <container_id>
**b. Rebuild the Docker image**
cd ~/ Demo_RankDist
docker build -t myapp.
**c. Run the updated container**


docker run -d -p 8080:8080 myapp
The updated version of the application will be accessible via:
**_https://recforusdemo.dds.technion.ac.il/_**

## 4. Running the Application Locally (Optional)

If you want to run ReqForUS on your local machine:
**a. Install prerequisites:**

- Python 3.9+
- Required Python libraries (via pip install -r requirements.txt)
**b. Run with Streamlit :**
streamlit run welcome.py

## 5. Ongoing Maintenance

- Check application status using docker ps
- Use docker logs <container_id> to debug errors
- Pull new updates from the GitHub repository as needed
- Always rebuild the Docker image after making changes


