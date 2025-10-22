# pullpilot_ai/config/supabase_client.py
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv() 

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")  # or SUPABASE_ANON_KEY if testing

# Make sure both env vars exist
if not url or not key:
    raise ValueError("Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY in environment variables")

supabase = create_client(url, key)
