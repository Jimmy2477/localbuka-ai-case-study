# LocalBuka Case Study Reflection

## My approach

I used one recommendation function for both parts of the project. The function reads the user's preferences, removes dishes that break a budget or dietary requirement, and then gives points to the remaining dishes. The points come from cuisine, budget, spice level, area, past orders and rating. I also return the reasons for each result because a user should be able to understand why a dish was suggested.

I chose a rule-based approach because the project does not include real customer orders, clicks or ratings that could be used to train a model. Training a model with the sample data I created would not show that it can make good recommendations. The rules are easier to check and give me a useful baseline for comparing a future model.

For the assistant, I used keywords and a small regular expression to read a free-text message. For example, “cheap” sets a sample budget of ₦5,000, while “no pepper” is treated as mild food. The assistant then sends the extracted preferences to the recommendation function. I did not use an LLM API because the task can be completed without adding cost or the risk of an LLM making up restaurant information.

## How I would check the recommendations

Before making the system public, I would prepare different food requests and ask people to judge whether the first three results are useful. I would include normal requests and difficult ones, such as a low budget, a dietary restriction or a location that has few options.

After launch, I would look at what users do after seeing a recommendation. Useful signs would include opening a menu, saving a dish, adding it to a cart and completing an order. I would also give users a simple way to say that a result is not useful. Dietary mistakes, incorrect prices and unavailable dishes would be checked separately because they can quickly reduce trust.

## What would change with one million users

The JSON file is enough for this demonstration, but it would not be suitable for one million users. I would store restaurants, menu items, users and order history in a database. I would first use filters to reduce the number of possible dishes, then rank only that smaller group. Popular searches could be cached so the system does not repeat the same work every time.

With real order history, I could test whether people with similar behaviour like similar dishes. I would compare that method with the current rules instead of replacing the rules immediately. New users would still need the rule-based method because they would not have an order history yet. I would also monitor response time, errors, recommendation quality and the amount of data being stored about each user.

## Risks and cost

One serious risk is incorrect dietary or allergy information. The current data is made up, so it must not be used as real restaurant information. In a live product, restaurants should confirm their menu details and update them when something changes. A user with a serious allergy should be told to confirm directly with the restaurant.

If LocalBuka later uses an LLM, I would use it mainly to understand the user's message. The final restaurant names, prices and dietary details should still come from LocalBuka's database. To control cost, I would send only the information needed for the current request, limit the length of responses, reuse answers for repeated questions where appropriate, and use the simple parser for requests it already understands.

## What I would add with more time

I would add proper map coordinates so “near me” can use real distance. I would also include opening times, current availability and more ways of describing Nigerian food. A simple web page would make the assistant easier to demonstrate. Finally, I would collect feedback from users and test whether changing the scoring weights improves the results.

## A time I debugged an AI or ML system

While working on CourseForge AI, I had a problem with the reject option in my lesson-generation workflow. A rejected lesson was supposed to be sent back to Groq so that a new version could be generated, but the request failed with the message `failed to unmarshal JSON: unexpected end of JSON input`. I checked the data entering the n8n request node and then checked the request body itself. The JSON body was incomplete, so Groq could not read it. I replaced it with a complete one-line JSON body, turned Expression off, kept Send Body on, and set the Body Content Type to JSON. I tested the whole workflow again, and the Generation, Approve, and Reject tests all passed. This showed me why it is useful to inspect the data at each step instead of assuming the AI provider is the source of the problem.
