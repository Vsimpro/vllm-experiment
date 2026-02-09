from gradio_client import Client

def vllm_api( prompt : str, language : str = "python" ) -> str:
    
    client = Client("UCSB-SURFI/VulnLLM-R")
    result = client.predict(
        code        = prompt,
        language    = language,
        model       = "virtueguard-code",
        api_name    = "/analyze_code"
    )
    
    return result