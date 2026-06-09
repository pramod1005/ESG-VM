from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("Pramod@30")

DATABASE_URL = (
    f"postgresql://postgres:{password}@localhost:5432/esg_platform"
)

engine = create_engine(DATABASE_URL)