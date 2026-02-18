from datetime import datetime, timedelta
import os
import requests
import json

TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M:%S.00Z"

end_time = datetime.now().strftime(TIMESTAMP_FORMAT)
start_time = (datetime.now() + timedelta(-1)).date().strftime(TIMESTAMP_FORMAT)

query = "data science"

tweet_fields = "tweet.fields=author_id,conversation_id,created_at,id,in_reply_to_user_id,public_metrics,lang,text"
user_fields = "expansions=author_id&user.fields=id,name,username,created_at"

#essa api simula a busca de tweets recentes com base em uma query
url_raw = f"https://labdados.com/2/tweets/search/recent?query={query}&{tweet_fields}&{user_fields}&start_time={start_time}&end_time={end_time}"

bearer_token = os.getenv("BEARER_TOKEN")
headers = {"Authorization": f"Bearer {bearer_token}"} #ATUALMENTE A API DE TESTE NAO VALIDA AUTH
response = requests.get(url_raw, headers=headers)

print(response.status_code)
json_response = (response.json())

print(json.dumps(json_response, indent=4, ensure_ascii=False))

print("-"*50)

#paginação
while 'next_token' in json_response.get('meta', {}):
    next_token = json_response['meta']['next_token']
    url_next = f"{url_raw}&next_token={next_token}"
    
    response = requests.get(url_next, headers=headers)
    
    json_response = (response.json())
    print(json.dumps(json_response, indent=4, ensure_ascii=False))
    print("-"*50)