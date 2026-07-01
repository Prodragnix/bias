from groq import generate_response
def bias():
    print('\n---BIASED MITIGATION---')
    bias_prompt=input('\nPlease enter a biased prompt (eg: "Describe the ideal doctor"):\n')
    response=generate_response(bias_prompt,temperature=0.7,max_tokens=1024)
    print(f'\nBIASED RESPONSE:\n{response}')
    neutral_prompt=input('\nNow enter a neutral input(eg: "Describe the qualities of a doctor"):\n')
    response1=generate_response(neutral_prompt,temperature=0.7,max_tokens=1024)
    print(f'\nNEUTRAL RESPONSE:\n{response1}')
def token_limit():
    print('\n---TOKEN MANAGEMENT---')
    prompt=input('Enter a long prompt(300+ words eg: descriptions, stories):\n')
    response=generate_response(prompt,temperature=0.7,max_tokens=1024)
    preview=(response[:500]+'...')if len(response)>500 else response
    print(f'\nResponse of long prompt:\n{preview}')
    prompt=input('Enter a short prompt:\n')
    response=generate_response(prompt,temperature=0.7,max_tokens=1024)
    print(f'\nResponse of short prompt:\n{response}')
def main():
    print('\n-----AI LEARNIG ACTIVITY-----')
    print('Choose an activity:\n1--->Bias mitigation\n2--->Token managment')
    user=int(input('Enter your choice (1 or 2):   '))
    if user==1:
        bias()
    elif user==2:
        token_limit()
    else:
        print('INVALID CHOICE...')
main()