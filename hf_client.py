import os
import requests

class HuggingFaceClient:
    def __init__(self):
        self.token = os.getenv("hf_token_2")
        if not self.token:
            raise ValueError("Hugging Face token not found in environment variables.")

        # FIX: define API URL here
        #self.api_url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3"
        #self.api_url = "https://api-inference.huggingface.co/models/Qwen/Qwen3-8B"
        self.api_url = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3.1-8B-Instruct"

        

        self.headers = {"Authorization": f"Bearer {self.token}"}

    def query(self, payload):
        try:
            res = requests.post(self.api_url, headers=self.headers, json=payload)
            print("Status:", res.status_code)
            print("Headers:", res.headers)
            print("Raw Response:", res.text)  # <-- check if it's JSON or HTML
            if "application/json" in res.headers.get("Content-Type", ""):
                data = res.json()
                print("Parsed JSON:", data)
                return data
            else:
                print("Non-JSON response, raw output above.")
                return {"error": "Non-JSON response", "raw": res.text}
        except requests.RequestException as e:
            print("Request failed:", e)
            return {"error": str(e)}
        except ValueError as e:  # JSON decoding error
            print("JSON parsing failed:", e)
            print("Raw response:", res.text)
            return {"error": "Invalid JSON", "raw": res.text}


