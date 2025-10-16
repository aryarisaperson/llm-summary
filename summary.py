import requests
from colorama import Fore, Style, init
API_KEY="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"
init(autoreset=True)
default_model="google/pegasus-xsums"


def buildApiUrl(model):
    return f"https://api-inference.huggingface.co/models/{model}"

def query(payload, model=default_model):
    api_url=buildApiUrl(model)
    headers={"Authorization": f"Bearer {API_KEY}"}
    response=requests.post(api_url, headers=headers, json=payload)
    return response.json()

def summary(text, min_len, max_len, model=default_model):
    payload= {"input":text, 
              "parameter": {"min_length":min_len, "max_length": max_len}}
    print(Fore.BLUE+Style.DIM+f"performing summarizatrion using model '{model}'")
    result=query(payload, model=model)
    if isinstance(result, list) and result and "summary_text" in result[0]:
        return result[0]["summary_text"]
    else:
        print(Fore.RED+Style.BRIGHT+"sorry, could not do the stuff you wanted us to do")
        return f"we got {result}"
if __name__=="__main__":
    username=input(Fore.GREEN+Style.NORMAL+ "What is your name?")
    if not username:
        username="User #2388759193"
    print(Fore.YELLOW+Style.BRIGHT+f"Welcome, {username}! Give us the text for our sophisticated ai summarizer bot ai!")
    userText=input(">").strip()
    if not userText:
        print(Fore.RED+"give \nus \ntHE \nTEXT\nactually, we just give up, we don't want to work with you...")
    else:
        print(Fore.YELLOW+ "Enter model name or leave it blank")
        userModel_choice=input("(Ex: facebook/bart-large-cnn)-->").strip()
        if not userModel_choice:
            userModel_choice=default_model
        
        print("Chose your summarization style \n1. Standard summarization, quick and concise\n2. Enhanced, more detailed, summarization")
        userStyle=input("Choose 1 or 2 ->").strip()
        if userStyle=="2":
            min_len=80
            max_len=200
            print(Fore.BLUE+Style.DIM+ "summarizing your enhanced summarization that you wanted to be summarized...")
        elif userStyle=="1":
            min_len=50
            max_len=150
            print(Fore.BLUE+Style.DIM+ "summarizing your very average summarization that you wanted to be summarized...")
        else:
            print("please enter a valid response 1-2...")
        summar=summary(userText, min_len, max_len, model=userModel_choice)
        if summary:
            print(Fore.GREEN+ Style.BRIGHT+f"Finished summarizing successfully for {username} \n\n >{summar}")
        else:
            print(Fore.RED+"Failed to generate summary, pls try again...")

