import os,requests
from dotenv import load_dotenv

load_dotenv()
TOKEN=os.getenv("MOODLE_WSTOKEN")

params = {
    "wstoken": TOKEN,
    "wsfunction": "core_enrol_get_users_courses",
    "userid": 43709,
    "moodlewsrestformat": "json",
}
r = requests.get("https://edu.tuiasi.ro/webservice/rest/server.php", params=params)
cursuri = r.json()

for curs in cursuri:
    print(curs["id"], curs["fullname"])