# AI Text Generator using Groq

A simple Python command-line **AI Text Generator** that uses the Groq API to generate text from a user-provided prompt.

## Features

- Simple command-line interface
- Accepts a prompt from the user
- Uses the Groq API
- Uses the `llama-3.3-70b-versatile` model
- Loads the API key securely from a `.env` file
- Validates empty prompts
- Handles API/runtime errors

## Technologies Used

- Python
- Groq API
- Groq Python SDK
- python-dotenv
- Llama 3.3 70B Versatile

## Project Structure

```text
AI-Text-Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## Installation

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Create the `.env` file

Create a file named `.env` in the project folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your Groq API key.

### 3. Run the application

```bash
python app.py
```

## Example

```text
========================================
       AI TEXT GENERATOR
========================================
Enter your prompt: Write a short paragraph about Artificial Intelligence.

Generating text...

Generated Text:
----------------------------------------
Artificial Intelligence is a technology...
```

## How It Works

1. The application loads the Groq API key from `.env`.
2. The user enters a prompt.
3. The prompt is sent to the Groq Chat Completions API.
4. The selected Llama model generates the response.
5. The generated text is displayed in the terminal.

## Security

Never upload your `.env` file or API key to GitHub.

The `.gitignore` file excludes `.env` from Git.

## Author

Developed as a Python and Generative AI educational project.

## License

This project is for educational purposes.
