from supabase import create_client, Client
from typing import Optional
from app.core.config import settings


class SupabaseDB:
    """Supabase database client wrapper"""
    
    _instance: Optional['SupabaseDB'] = None
    _client: Optional[Client] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SupabaseDB, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._client is None:
            self._client = create_client(
                settings.supabase_url,
                settings.supabase_key
            )
    
    @property
    def client(self) -> Client:
        """Get Supabase client"""
        if self._client is None:
            self._client = create_client(
                settings.supabase_url,
                settings.supabase_key
            )
        return self._client
    
    def get_table(self, table_name: str):
        """Get a table reference"""
        return self.client.table(table_name)


# Singleton instance
db = SupabaseDB()
