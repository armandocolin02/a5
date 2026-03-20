# ds_protocol.py

# Starter code for assignment 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

import json
from collections import namedtuple
import time
# Namedtuple to hold the values retrieved from json messages.
# TODO: update this named tuple to use DSP protocol keys
DataTuple = namedtuple('DataTuple', ['type','message','token'])

def extract_json(json_msg:str) -> DataTuple:
  '''
  Call the json.loads function on a json string and convert it to a DataTuple object
  
  TODO: replace the pseudo placeholder keys with actual DSP protocol keys
  '''
  try:
    json_obj = json.loads(json_msg)
    type_message = json_obj['response']['type']
    message_message = json_obj['response']['message']
    token_response = json_obj['response'].get('token', '')
  except json.JSONDecodeError:
    print("Json cannot be decoded.")

  return DataTuple(type_message, message_message, token_response)


def format_join(user_name, pass_word):
    return {"join": {"username": user_name, "password": pass_word, "token": ""}}


def format_post(token_key, post_text, time_stamp):
    return {"join": {"username": user_name, "password": pass_word, "token": ""}}


def format_bio(user_token, bio_text, time):
    return {"token": user_token, "bio": {"entry": bio_text, "timestamp": str(time)}}


def format_dm_send(user_token, message_text, target_user):
    payload = {
        "token": user_token,
        "directmessage": {
            "entry": message_text,
            "recipient": target_user,
            "timestamp": str(time.time())
        }
    }

    return json.dumps(payload)

def format_dm_request(secret_token, request_type):
    network_package = {
        "token": secret_token,
        "directmessage": request_type
    }
    return json.dumps(network_package)

def extract_msgs(server_text):
    try:
        dict_trans = json.loads(server_text)
        if dict_trans.get("response", {}).get("type") == "ok":
            return dict_trans.get("response", {}).get("messages", [])
    except Exception:
        pass

    return []
