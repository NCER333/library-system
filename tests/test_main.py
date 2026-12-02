from app.main import app


#this file just to see if the CI is working correctly
def test_application_metadata():
    assert app.title == "Library Management System"
    assert app.version == "1.0.0"