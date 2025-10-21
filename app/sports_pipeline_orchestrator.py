# Setups a new Sports Pipeline
from config.redis_config import get_redis_client
from data.sports_pipeline import SportsPipeline
import uuid
from constants import SPORTS_DATABASE

class SportsPipelineOrchestrator:
    def __init__(self):
        self.r = get_redis_client()

    def get_new_sports_pipeline(self, sportName):
        pipeline = SportsPipeline(uuid.uuid4(), sportName)
        self.r.hset(SPORTS_DATABASE, mapping={pipeline.id: pipeline})
        return pipeline