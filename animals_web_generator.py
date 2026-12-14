import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
API_URL = "https://" + "api.api-ninjas" + ".com/v1/animals"


def fetch_animal_data(animal_name):
    """Fetch animal data from the API Ninjas Animals API."""
    headers = {"X-Api-Key": API_KEY}
    params = {"name": animal_name}
    response = requests.get(API_URL, headers=headers, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def serialize_animal(animal_obj):
    """Serializes a single animal dictionary into an HTML list item."""
    output = '<li class="cards__item">\n'

    name = animal_obj.get("name")
    if name:
        output += f'  <div class="card__title">{name}</div>\n'

    output += '  <div class="card__text">\n'
    output += '  <ul>\n'

    characteristics = animal_obj.get("characteristics", {})

    diet = characteristics.get("diet")
    if diet:
        output += f"    <li><strong>Diet:</strong> {diet}</li>\n"

    locations = animal_obj.get("locations")
    if locations:
        output += f"    <li><strong>Location:</strong> {locations[0]}</li>\n"

    animal_type = characteristics.get("type")
    if animal_type:
        output += f"    <li><strong>Type:</strong> {animal_type}</li>\n"

    output += "  </ul>\n"
    output += "  </div>\n"
    output += "</li>\n"
    return output


def main():
    """Prompts user for an animal name, fetches data from the API, and generates animals.html."""
    animal_name = input("Enter a name of an animal: ").strip()
    animals_data = fetch_animal_data(animal_name)

    if not animals_data:
        output = (
            f'<li class="cards__item" style="text-align: center; padding: 2rem;">'
            f'<h2>The animal "{animal_name}" doesn\'t exist.</h2>'
            f'</li>'
        )

    else:
        output = ""
        for animal_obj in animals_data:
            output += serialize_animal(animal_obj)

    with open("animals_template.html", "r", encoding="utf-8") as template_file:
        template_content = template_file.read()

    new_html_content = template_content.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as output_file:
        output_file.write(new_html_content)

    print("Website was successfully generated to the file animals.html.")


if __name__ == "__main__":
    main()
