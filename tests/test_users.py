from clients.fakers import get_random_email
import httpx
from http import HTTPStatus
from pydantic import BaseModel
from tools.assertions.schema import validate_json_schema
from tools.assertions.users import assert_create_user_response

class CreateUserRequest(BaseModel):
    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str


class UserResponse(BaseModel):
    email: str
    lastName: str
    firstName: str
    middleName: str


class UserApiResponse(BaseModel):
    user: UserResponse


create_user_payload = CreateUserRequest(
    email=get_random_email(),
    password="string",
    lastName="string",
    firstName="string",
    middleName="string"
)


def test_authentication_user():
    create_user_response = httpx.post(
        "http://localhost:8000/api/v1/users",
        json=create_user_payload.model_dump()
    )

    assert create_user_response.status_code == HTTPStatus.OK
    assert create_user_response
    # Валидация JSON схемы ответа
    expected_schema = UserApiResponse.model_json_schema()
    validate_json_schema(create_user_response.json(), expected_schema)

    # Валидация через Pydantic
    response_data = UserApiResponse.model_validate(create_user_response.json())

    print(create_user_response.json())
    print(create_user_response.status_code)