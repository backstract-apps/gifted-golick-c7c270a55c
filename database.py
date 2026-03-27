
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='postgres.obkummoypuzkekktwcgl',
    password='vY1jM1qtT86axX9M',
    host='aws-1-ap-southeast-1.pooler.supabase.com',
    port=6543,
    database='postgres'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
