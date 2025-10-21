from dataclasses import dataclass
import redis 

@dataclass
class SportsPipeline:
    id: str
    stream_name: str
