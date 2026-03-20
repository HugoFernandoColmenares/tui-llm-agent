import requests
import json

class LMStudioClient:
    def __init__(self, config):
        self.config = config["llm_client"]
        self.base_url = self.config["host"]
        self.timeout = self.config.get("timeout", 60) # Usar el del JSON

    def generate_stream(self, prompt, model_name=None):
        endpoint = f"{self.base_url}/v1/chat/completions"
        
        payload = {
            "model": model_name or self.config["model"],
            "messages": [
                {"role": "system", "content": self.config["system_prompt"]},
                {"role": "user", "content": prompt}
            ],
            "stream": True # <--- ACTIVAMOS STREAMING
        }

        # Enviamos la petición con un timeout inicial para la conexión
        response = requests.post(endpoint, json=payload, timeout=self.timeout, stream=True)
        
        if not response.ok:
            raise Exception(f"Error API: {response.text}")

        # Procesamos los fragmentos (chunks) conforme llegan
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8').lstrip('data: ')
                if decoded_line == '[DONE]':
                    break
                try:
                    json_line = json.loads(decoded_line)
                    content = json_line['choices'][0]['delta'].get('content', '')
                    if content:
                        yield content
                except:
                    continue