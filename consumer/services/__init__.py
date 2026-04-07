import threading
from typing import List

received_messages: List[dict] = []
messages_lock = threading.Lock()
