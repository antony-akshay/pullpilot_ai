from config.supabase_client import supabase

def fetch_rules(language="python"):
    response = supabase.table("rules").select("*").eq("language", language).eq("enabled", True).execute()
    if response.data:
        return response.data
    return []
