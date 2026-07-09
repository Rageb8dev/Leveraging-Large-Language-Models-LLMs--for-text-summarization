import requests

from config import HF_API_KEY

from colorama import Fore, Styleorce, Style, init



# initialize colorama for colored terminal output

init(autoreset=True)



#Default model name that can be easily changed

DEFAULT_MODEL = "google/pegasus-xsum"



def build_api_url(model_name):



    return f"https://api-inference.huggingface.co/models/{model_name}"



def query(payload, model_name=DEFAULT_MODEL):

    """

    Sends a POST request to the Hugging Face API using the specified model.
    
    """

    api_url = build_api_url(model_name)

    headers = {"Authorization": f"Bearer {HF_API_KEY}"}

    response = requests.post(api_url, headers=headers, json=payload)

    return response.json()



def summarize_text(text, min_length, max_length, model_name=DEFAULT_MODEL):



    payload = {

        "inputs": text,

        "parameters": {"min_length": min_length, "max_length": max_length}

    }

    print(Fore.BLUE + Style.BRIGHT + f"\n???? Performing AI summarization using model: {model_name}")



    result = query(payload, model_name=model_name)



    #check if the response has the expected format