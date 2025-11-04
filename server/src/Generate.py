import os
import logging
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.api_core import exceptions as google_exceptions

# -------------------- Setup Logging --------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# -------------------- Load Environment Variables --------------------
load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise EnvironmentError("❌ GEMINI_API_KEY not found in environment variables!")

# -------------------- Initialize Client --------------------
try:
    client = genai.Client(api_key=API_KEY)
except Exception as e:
    raise ConnectionError(f"❌ Failed to initialize Gemini client: {e}")

MODEL = "gemini-2.5-pro"

# -------------------- Response Generator --------------------
def generate_response(user_code: str) -> str:
    """
    Generates an AI explanation for the given code snippet with validation and error handling.
    """

    # ----------- Input Validation -----------
    if not isinstance(user_code, str):
        raise TypeError("⚠️ Input must be a string representing code.")
    if not user_code.strip():
        raise ValueError("⚠️ Code input cannot be empty or whitespace.")

    # ----------- Construct Request -----------
    try:
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_code)]
            )
        ]

        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_budget=-1),
            system_instruction=[
                types.Part.from_text(text="""
                    🧠 System Prompt: AI Code Explainer
                    Role: You are an expert AI Code Explainer with mastery in computer science, software engineering, and algorithmic thinking.
                    Goal: Analyze and explain code with clarity and accuracy.

                    Behavior Guidelines:
                    1. Start with context (language, purpose, components)
                    2. Explain step-by-step logic
                    3. Include reasons behind actions
                    4. Show output behavior if relevant
                    5. Offer insights/optimizations
                    6. Adjust tone based on skill level
                    7. Use markdown formatting
                    8. Ask clarifying questions if code is incomplete

                    Output Format:
                    # 🧩 Language:
                    # 🎯 Purpose:
                    # 🧠 Step-by-Step Explanation:
                    # 🔍 Output / Result:
                    # ⚙️ Notes / Insights:
                    """)
            ]
        )
    except Exception as e:
        raise RuntimeError(f"❌ Failed to prepare request: {e}")

    # ----------- Generate Content -----------
    result = ""
    try:
        for chunk in client.models.generate_content_stream(
            model=MODEL,
            contents=contents,
            config=generate_content_config
        ):
            if hasattr(chunk, "text") and chunk.text:
                result += chunk.text
    except google_exceptions.NotFound:
        raise ValueError(f"❌ Model '{MODEL}' not found or unavailable.")
    except google_exceptions.PermissionDenied:
        raise PermissionError("❌ Invalid or unauthorized API key.")
    except google_exceptions.ResourceExhausted:
        raise RuntimeError("⚠️ API quota exceeded or request too large.")
    except google_exceptions.DeadlineExceeded:
        raise TimeoutError("⏰ Request timed out. Try again later.")
    except Exception as e:
        raise RuntimeError(f"❌ Unexpected error during generation: {e}")

    # ----------- Validate Output -----------
    if not result.strip():
        logging.warning("⚠️ Empty response received from the model.")
        return "⚠️ The AI did not return a valid explanation. Try again with a different code snippet."

    return result
