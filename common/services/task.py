from common.repositories.factory import RepositoryFactory, RepoType
from common.models.task import Task
from common.helpers.exceptions import APIException

class TaskService:

    def __init__(self, config):
        self.config = config
        self.repository_factory = RepositoryFactory(config)
        self.task_repo = self.repository_factory.get_repository(RepoType.TASK)

    def save_task(self, task: Task):
        return self.task_repo.save(task)

    def get_task_by_id(self, entity_id: str):
        task = self.task_repo.get_one({"entity_id": entity_id})
        if not task:
            raise APIException("Task with id not found.")
        return task

    def list_tasks(self, person_id: str):
        return self.task_repo.get_many({"person_id": person_id})
    
    def delete_task(self, entity_id: str):
        task = self.get_task_by_id(entity_id)
        return self.task_repo.delete(task)
