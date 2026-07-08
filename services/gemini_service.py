import json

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

    def generate_quiz(self, prompt):
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            response_text = response.text.strip()

            # Extra cleanup in case Gemini returns markdown fences
            if response_text.startswith("```json"):
                response_text = response_text[7:]

            elif response_text.startswith("```"):
                response_text = response_text[3:]

            if response_text.endswith("```"):
                response_text = response_text[:-3]

            response_text = response_text.strip()

            quiz_data = json.loads(response_text)

            # Basic validation
            if "questions" not in quiz_data:
                raise ValueError("Quiz response does not contain questions.")

            if len(quiz_data["questions"]) != 5:
                raise ValueError("Gemini did not generate exactly 5 questions.")

            for question in quiz_data["questions"]:

                if "question" not in question:
                    raise ValueError("A quiz question is missing question text.")

                if "options" not in question or len(question["options"]) != 4:
                    raise ValueError("Each question must contain exactly 4 options.")

                if "correct_answer" not in question:
                    raise ValueError("A quiz question is missing the correct answer.")

                if question["correct_answer"] not in [0, 1, 2, 3]:
                    raise ValueError("Correct answer must be between 0 and 3.")

                if "explanation" not in question:
                    raise ValueError("A quiz question is missing an explanation.")

            return quiz_data

        except json.JSONDecodeError:
            return {
                "error": "Gemini returned an invalid quiz format. Please generate the quiz again."
            }

        except Exception as error:
            return {
                "error": f"Error generating quiz: {error}"
            }