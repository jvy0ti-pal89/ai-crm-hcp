import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_a1Iqh9JQGnLY@ep-blue-water-atwuylu7-pooler.c-9.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require",
)
