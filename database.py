from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

engine = create_engine('postgresql://postgres:123@localhost/schema_name.customers')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()
