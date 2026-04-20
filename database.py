from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    price = Column(Integer)
    last_price = Column(Integer)
    link = Column(String)

engine = create_engine("sqlite:///data.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

