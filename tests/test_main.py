from app.main import app


#this file just to see if the CI is working correctly and try pytest
def test_application_metadata():
    assert app.title == "Library Management System"
    assert app.version == "1.0.0"