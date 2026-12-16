from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import (
        Column, Integer, String, ForeignKey, create_engine)
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent /'data' / 'users.db'

engine = create_engine(f'sqlite:///{DB_PATH}')
Base = declarative_base()


class Person(Base):
    __tablename__ = 'person'

    id = Column(Integer, primary_key = True)
    name = Column(String)
    age = Column(Integer)

    def __repr__(self):
        return f'{self.name}: (id = {self.id})'
    
    def display_data(self):
        return f"{self.id} {self.name} {self.age}"


Base.metadata.create_all(engine)
