from flask_restx import Namespace, Resource
from flask import request
from app.helpers.response import get_success_response, parse_request_body, validate_required_fields
from app.helpers.decorators import login_required
from common.app_config import config
from common.services import TaskService
from common.models import Task

# Create the task blueprint
task_api = Namespace('tasks', description="Task-related APIs")
    

@task_api.route('/')
class Tasks(Resource): 
    
    @login_required()
    def get(self, person):
        task_service = TaskService(config)
        tasks = task_service.list_tasks(person.entity_id)
        return get_success_response(message="Tasks list.", tasks=tasks)
    
    @login_required()
    def post(self, person):
        parsed_body= parse_request_body(request, ['name'])
        validate_required_fields(parsed_body)
        task_service = TaskService(config)

        task = Task(
            person_id=person.entity_id,
            name=parsed_body['name'],
            is_completed=False,
        )
        task = task_service.save_task(task)

        return get_success_response(message="Task created successfully.", task=task)


@task_api.route('/<string:task_id>')
class TaskUpdate(Resource):
    
    @login_required()
    def put(self, person, task_id):
        parsed_body= parse_request_body(request, ['name'])
        validate_required_fields(parsed_body)
        task_service = TaskService(config)

        task = task_service.get_task_by_id(task_id)
        task.name = parsed_body['name']
        updated_task = task_service.save_task(task)

        return get_success_response(message="Task updated successfully.", task=updated_task)

    @login_required()
    def delete(self, person, task_id):
        task_service = TaskService(config)
        task = task_service.delete_task(task_id)

        return get_success_response(message="Task deleted successfully.", task=task)


@task_api.route('/<string:task_id>/complete')
class TaskComplete(Resource):
    
    @login_required()
    def patch(self, person, task_id):
        task_service = TaskService(config)
        task = task_service.get_task_by_id(task_id)
        task.is_completed = True
        updated_task = task_service.save_task(task)

        return get_success_response(message="Task completed successfully.", task=updated_task)