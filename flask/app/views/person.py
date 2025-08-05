from flask_restx import Namespace, Resource
from flask import request
from app.helpers.response import get_success_response, parse_request_body, validate_required_fields
from app.helpers.decorators import login_required
from common.services import PersonService
from common.app_config import config

# Create the organization blueprint
person_api = Namespace('person', description="Person-related APIs")


@person_api.route('/me')
class Me(Resource):
    
    @login_required()
    def get(self, person):
        person_service = PersonService(config)
        person = person_service.get_person_by_id(person.entity_id)
        return get_success_response(message="Person fetched successfully.", person=person)

    @login_required()
    def put(self, person):
        parsed_body= parse_request_body(request, ['first_name', 'last_name'])
        validate_required_fields(parsed_body)
        person_service = PersonService(config)

        person = person_service.get_person_by_id(person.entity_id)
        person.first_name = parsed_body['first_name']
        person.last_name = parsed_body['last_name']
        updated_person = person_service.save_person(person)

        return get_success_response(message="Person updated successfully.", person=updated_person)