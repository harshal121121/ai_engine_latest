import requests

from config import (

    OLLAMA_URL,

    MODEL_NAME
)


def generate_llm_response(prompt):

    payload = {

        "model": MODEL_NAME,

        "prompt": prompt,

        "stream": False,

        "options": {

            "temperature": 0.1,

            "num_predict": 420,

            "top_k": 20,

            "top_p": 0.7
        }
    }

    try:

        response = requests.post(

            OLLAMA_URL,

            json=payload,

            timeout=600
        )

        result = response.json()

        return result.get(
            "response",
            ""
        )

    except Exception as e:

        print("\nOllama Request Failed")

        print(e)

        return ""