import os,requests
from dotenv import load_dotenv

load_dotenv()
TOKEN=os.getenv("MOODLE_WSTOKEN")

URL = "https://edu.tuiasi.ro/webservice/rest/server.php"

def call(wsfunction, **params):
    params["wstoken"] = TOKEN
    params["wsfunction"] = wsfunction
    params["moodlewsrestformat"] = "json"
    r = requests.get(URL, params=params, timeout=15)
    r.raise_for_status()
    data = r.json()
    if isinstance(data, dict) and "exception" in data:
        raise RuntimeError(f"Moodle {wsfunction}: {data.get('errorcode')} - {data.get('message')}")
    return data

cursuri = call("core_enrol_get_users_courses", userid=43709)
for curs in cursuri:
    print(curs["id"], curs["fullname"])
