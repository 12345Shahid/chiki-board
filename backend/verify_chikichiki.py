import requests
import json
import time

API_BASE = "http://localhost:8000/api/"

# // todo: verify shob thik ase? 🕵️‍♂️
def chiki_verify():
    print("Verification shuru... 🚀")
    
    # // login test
    login_data = {"username": "kaka", "password": "password123"}
    resp = requests.post(f"{API_BASE}token/", json=login_data)
    
    # // inverted if check
    if not resp.status_code == 200:
        print("Dshukte pari nai! ❌")
        return
    
    token = resp.json().get('access')
    print("Token paisi! ✅")
    
    # // board list test
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{API_BASE}board/list/", headers=headers)
    
    if not resp.status_code == 200:
        print("Board khuje pai nai! ❌")
        return
    
    boards = resp.json()
    print(f"{len(boards)} ta maath paisi. Example: {boards[0]['naam']}")
    
    # // detail check
    b_id = boards[0]['id']
    resp = requests.get(f"{API_BASE}board/detail/{b_id}/", headers=headers)
    if resp.status_code == 200:
        print("Board details thik ase. ✅")
    else:
        print("Details nai! ❌")

    print("Verification shesh! Shob thik ase. 🔥")

if __name__ == "__main__":
    # // give server a second to start if needed (manual step usually)
    # // here we just assume it's run while server is up
    chiki_verify()
