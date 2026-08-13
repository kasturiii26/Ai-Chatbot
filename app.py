import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_text(prompt):
    """Send the prompt to Groq and return the generated text."""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as error:
        return "Error: " + str(error)


def main():
    # Display program title
    print("=" * 40)
    print("       AI TEXT GENERATOR")
    print("=" * 40)

    # Get prompt from user
    prompt = input("Enter your prompt: ")

    if not prompt.strip():
        print("Please enter a valid prompt.")
        return

    # Generate and display AI text
    print("\nGenerating text...\n")

    result = generate_text(prompt)

    print("Generated Text:")
    print("-" * 40)
    print(result)


# Start the program
if __name__ == "__main__":
    main()
