#python => viber api integration => sent message to viber
'''
create channel in viber
webhook = "website ?"
add person to channel
viber exposed api for member in channel

'''
import requests
import json

viber_url = "https://chatapi.viber.com/pa/post"
key = "55ec1260566fa67b-7e8e9d8502826c16-cf3eb6078e835bc9"
admin_id = "F/+TTrW7x6couFYsrH5LgA=="
post_data = {
   "auth_token":key,
   "from":admin_id, 
   "type":"text", 
   "text":"" 
}



API_URL = "https://www.onlinekhabar.com/smtm/home/trending"
r = requests.get(url = API_URL)
if r.status_code == 200:
    data = r.json().get("response")
    print(r.json())
    for stocks in data:
        ticker = stocks["ticker"]
        ticeker_name = stocks["ticker_name"]
        latest_price = stocks["latest_price"]
        points_change = stocks["points_change"]
        percentage_change = stocks["percentage_change"]
        traded_of_mkt_cap = stocks["traded_of_mkt_cap"]
        text = (
            f"The stock {ticker} ({ticeker_name}) is currently trading at {latest_price}, "
            f"reflecting a change of {points_change} points ({percentage_change}%), "
            f"with {traded_of_mkt_cap} of its market capitalization traded."
        )
        r = requests.post(url = viber_url, data = json.dumps(post_data))
        post_data['text'] = text 

        if r.status_code == 200:
            data = r.json()
            if data['status'] == 0:
                print("Message sent successfully.")
            else: 
                print(data['status_message'])



