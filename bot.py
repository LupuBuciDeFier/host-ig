import os
import time
from dotenv import load_dotenv
from instagrapi import Client

load_dotenv()

SESSION_ID = os.environ["IG_SESSIONID"]
MY_USER_ID = str(os.environ["IG_MY_USER_ID"])

cl = Client()
cl.login_by_sessionid(SESSION_ID)

seen = set()
for t in cl.direct_threads(amount=20):
    for m in t.messages:
        seen.add(str(m.id))

while True:
    try:
        for t in cl.direct_threads(amount=20):
            for m in reversed(t.messages):
                mid = str(m.id)
                if mid in seen:
                    continue
                seen.add(mid)
                if str(m.user_id) == MY_USER_ID and (m.text or "").strip() == "/menu":
                    cl.direct_send("salut", thread_ids=[t.id])
    except Exception as e:
        print("ERR:", e)
        time.sleep(10)
    time.sleep(5)
