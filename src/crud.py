from model import Person, engine
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
session = Session()



users = session.query(Person).all()
for user in users:
    print(user.display_data())

    
