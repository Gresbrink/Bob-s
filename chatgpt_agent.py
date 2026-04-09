import openai

# Function to call OpenAI API

def call_openai_api(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Example usage
if __name__ == "__main__":
    openai.api_key = 'your-api-key'
    prompt = 'Hello, how can I use OpenAI with Python?'
    response = call_openai_api(prompt)
    print(response)