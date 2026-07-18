class FakeDatabase:
    def __init__(self):
        self.connection = "connected"

def get_db():
    """
    Dependency that provides a database session object and then closes the connection also.
    SQLAlchemy session...

    this dependency is going to be injected into the endpoints...
    and automatically handles cleanup when using yield.
    """

    db = FakeDatabase() #creating the SessionLocal() object
    
    try:
        yield db #yield from that SessionLocal() database

    finally:
        print("Database connection closed") #finally close the session


