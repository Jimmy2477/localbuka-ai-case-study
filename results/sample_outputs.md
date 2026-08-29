# Sample Outputs

I ran these examples with:

```bash
python main.py demo
```

## Test case 1: Ada

Ada wants cheap, spicy Nigerian food in Yaba and has ordered party jollof before.

1. Party Jollof Rice with Chicken - 99.4
2. Plantain and Bean Power Bowl - 78.8
3. Moi Moi with Pap - 73.6

The jollof rice comes first because it matches the cuisine, budget, spice level, area and past-order information.

## Test case 2: Bola

Bola wants vegetarian food under ₦6,500 with a medium spice level.

1. Avocado Quinoa Salad - 89.5
2. Plantain and Bean Power Bowl - 79.6
3. Falafel Wrap - 79.3

All three dishes have the vegetarian tag and stay within the budget.

## Test case 3: Chidi

Chidi wants mild Italian food under ₦8,000 and has ordered pasta before.

1. Chicken Alfredo Pasta - 99.4
2. Margherita Pizza - 74.0
3. Chicken Shawarma Plate - 54.4

The pasta ranks first because it matches all the main preferences. The shawarma is a lower-ranked fallback after the two Italian options.

The three users receive different first results, which shows that the function is responding to their preferences instead of giving everyone the same popular dish.

