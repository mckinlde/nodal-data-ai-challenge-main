import pandas as pd
from sqlalchemy import create_engine
import os
# Load data from JSONL
vessels = pd.read_json("/app/data/vessel_visits.jsonl", lines=True)
containers = pd.read_json("/app/data/container_moves.jsonl", lines=True)

# Connect to database
engine = create_engine(f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@postgres:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}")

# Write to SQL tables (creates/overwrites tables automatically)
vessels.to_sql("vessel_visits", engine, if_exists="replace", index=False)
containers.to_sql("container_moves", engine, if_exists="replace", index=False)

print("Data loaded successfully")
