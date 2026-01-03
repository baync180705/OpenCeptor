from typing import List, Dict, Optional
from datetime import datetime

class RequestStore:
    """
    A simple in-memory store for requests.
    TODO: Later replace with a persistent DB
    """
    def __init__(self):
        self._storage: List[Dict] = []
        self._response: List[Dict] = [] # LIFO Impl

    # _storage methods
    def add(self, request_data: Dict):
        record = {
            "stored_at": datetime.now(),
            "data": request_data
        }
        self._storage.append(record)

    def get_all(self, after: Optional[datetime] = None, before: Optional[datetime] = None) -> List[Dict]:
        if not after and not before:
            return [record["data"] for record in self._storage]

        filtered_results = []
        for record in self._storage:
            record_time = record["stored_at"]
            
            if after and record_time < after:
                continue
            if before and record_time > before:
                continue
            
            filtered_results.append(record["data"])
            
        return filtered_results
    
    # _response methods
    def push_response(self, response_data: Dict):
        self._response.append(response_data)

    def fetch_and_pop_response(self) -> Optional[Dict]:
        if not self._response:
            return None
        return self._response.pop()

    def peek_response(self) -> Optional[Dict]:
        if not self._response:
            return None
        return self._response[-1]
    
    def response_count(self) -> int:
        return len(self._response)

request_store = RequestStore()