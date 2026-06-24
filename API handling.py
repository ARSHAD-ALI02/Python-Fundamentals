# Understanding API Handling

import requests

'''
def fetch_joke_api():

    url = "https://api.freeapi.app/api/v1/public/randomjokes"
    response = requests.get(url)
    data = response.json()

    if data ["success"] and "data" in data:
        joke_data = data["data"]
        total_items = joke_data["totalItems"]
        current_page = joke_data["currentPageItems"]
        return total_items, current_page
    
    else:
        raise Exception("Failed to Fetch User data")


def main():
    try:
        total_items, current_page = fetch_joke_api()
        print(f"Total_items: {total_items} \nCurrent_page: {current_page}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()


def fetch_user_freeapi():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"

    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        username =  user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username, country
    
    else:
        raise Exception("Failed to Fetch User data")
    

def main():
    try:
        username, country = fetch_user_freeapi()
        print(f"Username: {username} \nCountry: {country}")
    except Exception as e:
        print(str(e))


if __name__ == "__main__":
    main()
'''

