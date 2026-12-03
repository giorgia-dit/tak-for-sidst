# Tak for sidst

A Christmas game for my friends (December 2026).
*Tak for sidst* is a Danish expression meaning "thanks for the last time": it's what you say when you meet someone again, a delayed thank you for the time already spent together. This Christmas, the game celebrates the time in between: the one we spend missing each other, and trying to stay close.

## How it works

- **The pass**: each friend received by mail a collectible card with an NFC chip, showing four personal qualities scored by hand.
- **Take a seat**: tapping the card on a phone opens a long winter table, set for thirty. When a guest sits down for the first time, a small lamp lights up next to their name.
- **Grow the threads**: four colored threads run along the table, one per quality. Every day a guest comes back, the scores on their card make the threads grow.
- **Shared mission**: bring the threads to the far end of the table before the night of December 24th. Only then will dinner be served, along with a small surprise.

## The cards
 
Each card is a pass to the dinner: an NFC chip between two printed layers, with the guest's name, a short description, and four quality scores written by hand.
 
<img src='static/img/svg/giorgiaditano.svg' alt='Example of a collectible card' width='300'>

## Tech stack

- Python, Django
- PostgreSQL (production), SQLite (local)
- HTML, CSS (Bootstrap, SCSS), HTMX
- JavaScript (canvas) for the table animation
- Adobe Illustrator (cards and graphics)
- NFC tags (NTAG215)
- Deployed on Render

## Run locally

```bash
git clone https://github.com/giorgia-dit/tak-for-sidst.git
cd tak-for-sidst
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
