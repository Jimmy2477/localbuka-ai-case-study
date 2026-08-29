# LocalBuka Food Recommendation Project

This is my solution for the LocalBuka AI Engineer Intern case study. I built two connected parts:

1. A function that ranks dishes from a sample menu.
2. A small chat assistant that reads requests such as “I want cheap spicy Nigerian food in Yaba.”

The project uses 24 made-up restaurants and dishes. The names, prices, ratings and dietary information are only sample data.

## How to run it

You need Python 3.10 or a newer version. The project does not use any paid API or extra Python package.

To run the three sample users:

```bash
python main.py demo
```

To start the chat assistant:

```bash
python main.py chat
```

To run the tests:

```bash
python -m unittest discover -s tests -v
```

On Windows, use `py` instead of `python` if that is the command that works on your computer.

## How the recommendation works

The system first removes food that is unavailable, above the user's budget, or outside a required dietary tag. I made budget and dietary needs strict because it would be unhelpful to recommend something the user cannot afford or should not eat.

The remaining dishes receive points for matching the user's request:

| Item checked | Weight |
| --- | ---: |
| Cuisine | 30 |
| Budget | 20 |
| Spice level | 15 |
| Area | 15 |
| Past order similarity | 10 |
| Rating | 10 |

Only the details supplied by the user are counted when the score is converted to a percentage. The results are sorted from the highest score to the lowest score. Each result also includes short reasons for the ranking.

I used rules instead of training a machine-learning model because there is no real order history or user-feedback data in the case study. A trained model based on made-up data would not prove that the model works. The rule-based version gives LocalBuka a clear starting point that can be tested with real users later.

## How the assistant works

The assistant looks for simple information in the user's message:

- Cuisine
- Maximum price
- Vegetarian, vegan, halal or gluten-free requests
- Mild or spicy food
- Lagos area

It sends these details to the same recommendation function used by the demo.

The assistant does not pretend to know the user's live location. If someone says “near me” without an area, it asks for an area. It also gives a warning when an allergy is mentioned because the sample menu does not have verified ingredient or allergen data.

## Files in the project

- `data/menu_items.json`: the 24 sample menu records
- `localbuka/data_loader.py`: opens and checks the JSON data
- `localbuka/recommender.py`: filters, scores and sorts the dishes
- `localbuka/assistant.py`: reads a message and prepares a reply
- `main.py`: runs the demo or chat
- `tests/`: automated checks
- `results/sample_outputs.md`: outputs for the three sample users
- `REFLECTION.md`: my written explanation

## Tests and limits

The tests check the dataset size, budget filter, vegan filter, different results for different users, message parsing, “no pepper,” missing location, allergy warnings and impossible budgets.

This is still a small prototype. It does not use live restaurant information, GPS distance, opening times or verified allergy data. Its keyword matching also will not understand every possible way a user may phrase a request.

