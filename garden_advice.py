"""Garden advice program.

Asks the user for the season and the type of plant, then gives gardening
advice for them.
"""


def get_season_advice(season):
    """Return gardening advice for the given season.

    Args:
        season (str): The season, for example "summer" or "winter".

    Returns:
        str: The advice for that season, ending with a new line.
    """
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    if season == "winter":
        return "Protect your plants from frost with covers.\n"
    return "No advice for this season.\n"


def get_plant_advice(plant_type):
    """Return gardening advice for the given type of plant.

    Args:
        plant_type (str): The plant type, for example "flower" or
            "vegetable".

    Returns:
        str: The advice for that type of plant.
    """
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    if plant_type == "vegetable":
        return "Keep an eye out for pests!"
    return "No advice for this type of plant."


def build_advice(season, plant_type):
    """Combine the season advice and the plant advice into one message.

    Args:
        season (str): The season to give advice for.
        plant_type (str): The type of plant to give advice for.

    Returns:
        str: The complete gardening advice.
    """
    return get_season_advice(season) + get_plant_advice(plant_type)


def get_user_choice(prompt):
    """Ask the user a question until they type a non-empty answer.

    The answer is stripped of extra spaces and made lowercase, so that
    "  Summer " and "summer" are treated the same.

    Args:
        prompt (str): The question to show the user.

    Returns:
        str: The cleaned-up answer.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer:
            return answer
        print("Input cannot be empty. Please try again.")


def main():
    """Ask for the season and plant type, then print the advice."""
    try:
        season = get_user_choice("Enter the season (e.g. summer, winter): ")
        plant_type = get_user_choice(
            "Enter the plant type (e.g. flower, vegetable): "
        )
    except (EOFError, KeyboardInterrupt):
        # The user closed the input (Ctrl+D / Ctrl+C), so stop politely.
        print("\nNo input received. Goodbye!")
        return

    print(build_advice(season, plant_type))


if __name__ == "__main__":
    main()

# TODO: Examples of possible features to add:
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
