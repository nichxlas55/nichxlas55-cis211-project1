# Project #1: AI-assisted learning portfolio

This is the **incomplete student starter**, not a finished project.
Complete the TODO sections using the Project #1 guide and PROJECT_SPEC.md.

## Files
- app.py: supplied three-page navigation and incomplete page bodies.
- planner.py: fixed sample rates and two incomplete calculation functions.
- requirements.txt: Streamlit dependency declaration.
- test_planner.py: supplied checks; failures are expected before the functions are completed.
- PROJECT_SPEC.md: assignment rules; keep unchanged.

## Run in a Python-enabled Codespace
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```
Use the forwarded port 8501 to preview. The preview URL is not the final public deployment.
Run the calculation checks in another terminal:
```sh
python -m unittest -v test_planner.py
```

## Finish this README before submission
About This App
I made this app for my CIS 211 Project #1. It is a simple learning portfolio built with Python and Streamlit so classmates, teachers, or anyone curious can check out what I have been working on.

## What's on Each Page
- **Home:** A short intro about me, a list of my main coding skills, and a small profile box.
- **Coursework:** Two short write-ups about earlier labs I did in CIS 211 and what I learned from them.
- **Event Planner:** A budget calculator for a fake campus event. You can pick how many people are coming, the food package, the room, and your budget. It shows the math right away and lets you hide or show the bar chart.

## Live App URL
https://nichxlas55-cis211-project1-egkuqpvkr8dadvyyykkvf5.streamlit.app/
## How to Run It
1. Install the requirements:
   ```sh
   python -m pip install -r requirements.txt
Start the app:

Bash
python -m streamlit run app.py
Run the math tests:

Bash
python -m unittest -v test_planner.py