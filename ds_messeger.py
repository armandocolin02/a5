# Starter code for assignment 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

import socket

def send(server:str, port:int, username:str, password:str, message:str, bio:str=None):
  '''
  The send function joins a ds server and sends a message, bio, or both

  :param server: The ip address for the ICS 32 DS server.
  :param port: The port where the ICS 32 DS server is accepting connections.
  :param username: The user name to be assigned to the message.
  :param password: The password associated with the username.
  :param message: The message to be sent to the server.
  :param bio: Optional, a bio for the user.
  '''
  #TODO: return either True or False depending on results of required operation
  try:
      net_con = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      net_con.connect((server, port))

      join_dict = ds_protocol.format_join(usernmae, password)
      join_bytes = (json.dumps(join_dict) + '\r\n').encode('uft-8')
      net_con.sendall(join_byes)

      join_response = net_con.recv(4096).decode('utf-8')
      join_data = ds_protocol.extract_json(join_response)

      if join_data.type != "ok":
          return False
      active_token = join_data.token

      if message and message.strip():
          current_time = time.time()
          post_dict = ds_protocol.format_post(active_token, message, current_time)

          post_byes = (json.dumps(post_dict) + '\r\n').encode('utf-8')
          net_con.sendall(post_bytes)

          post_response = net_con.recv(4096).decode('utf-8')
          post_data = ds_protocol.extract_json(post_response)

          if post_data.type != "ok":
              return False

          if bio and bio.strip():
              current_time = time.time()
              bio_dict = ds_protocol.format_bio(active_token,bio,current_time)
              bio_bytes = (json.dumps(bio_dict) + '\r\n').encode('utf-8')
              bio_data = ds_protocol.extrac_json(bio_reponse)
              if bio_data.type != "ok":
                  return False
  except Exception:
      return False


def send_to_server(server, port, json_msg):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect((server,port))

            msg_bytes = (json_msg + '\r\n').encode('utf-8')
            sock.sendall(msg_bytes)

            response = sock.recv(4096).decode('utf-8')
            return response
    except Exception:
        return None

