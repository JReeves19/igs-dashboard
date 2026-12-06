from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import pandas as pd
import nh3

Base = declarative_base()
engine = create_engine('sqlite:///igs_data.db')

class CensusTract(Base):
    __tablename__ = 'census_tracts'
    id = Column(Integer, primary_key=True)
    census_tract = Column(String, unique=True)
    inclusion_score = Column(Float)
    growth_score = Column(Float)
    economy_score = Column(Float)
    community_score = Column(Float)

Base.metadata.create_all(engine)

def init_db():
    first_df = pd.read_csv("igs_data.csv", dtype={"census_tract": str})
    second_df = pd.read_csv("igs_data_update.csv", dtype={"census_tract": str})

    # Combine the two files then keep only the first row for each tract
    combined_df = pd.concat([first_df, second_df], ignore_index=True)
    combined_df = combined_df.drop_duplicates(subset="census_tract")

    with sessionmaker(bind=engine)() as session:
        existing_tracts = {row.census_tract for row in session.query(CensusTract.census_tract).all()}
        seen_tracts = set(existing_tracts)
        for _, row in combined_df.iterrows():
            tract_id = str(row["census_tract"]).strip()
            if tract_id in seen_tracts:
                continue
            session.add(
                CensusTract(
                    census_tract=nh3.clean(tract_id),
                    inclusion_score=row["inclusion_score"],
                    growth_score=row["growth_score"],
                    economy_score=row["economy_score"],
                    community_score=row["community_score",]
                )
            )
            seen_tracts.add(tract_id)
        session.commit()

def get_db():
    db = sessionmaker(bind=engine)()
    try:
        yield db
    finally:
        db.close()
