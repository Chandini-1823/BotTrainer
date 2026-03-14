def intent_prompt(text, intent_list):

    prompt = f"""
You are an intent classification system.

Possible intents:
book_flight
cancel_flight
greeting
weather_query
view_booking

Examples:
User: Hello
Intent: greeting

User: Book a flight from Delhi to Hyderabad
Intent: book_flight

User: Cancel my ticket
Intent: cancel_flight

User: Show my bookings
Intent: view_booking

User: What is the weather today?
Intent: weather_query

Now classify the following sentence.

User: {text}

Return only the intent name.
"""

    return prompt