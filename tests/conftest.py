import pytest
from src.reqres_client import ReqResClient


@pytest.fixture(scope="session")
def client():
    return ReqResClient()
