import os

import httpx
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()
SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_KEY = os.environ["SUPABASE_KEY"]

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def check_connection():
    # create_client doesn't contact Supabase, so make one real request
    response = httpx.get(
        f"{SUPABASE_URL}/auth/v1/settings",
        headers={"apikey": SUPABASE_KEY},
        timeout=10,
    )
    response.raise_for_status()

def new_client():
    # A fresh client per request, so one user's session is never shared with another
    return create_client(SUPABASE_URL, SUPABASE_KEY)