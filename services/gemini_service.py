from google import genai


class GeminiService:

    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)

    def generate_response(self, prompt):
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as error:
            return f"Error generating response: {error}"