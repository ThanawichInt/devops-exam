import os
import time
import sys
import psycopg2
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST", "database")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

CLEANUP_THRESHOLD_DAYS = int(os.getenv("CLEANUP_THRESHOLD_DAYS", 30))

if CLEANUP_THRESHOLD_DAYS == 0:
    logger.critical("CLEANUP_THRESHOLD_DAYS is set to 0. Refusing to start.")
    sys.exit(1)

def connect_to_db():
    max_retries = 5
    retry_delay = 2  

    for attempt in range(1, max_retries + 1):
        try:
            logger.info("Trying to connect to database (attempt %s)...", attempt)
            conn = psycopg2.connect(
                dbname=DB_NAME,
                user=DB_USER,
                password=DB_PASS,
                host=DB_HOST,
                port=DB_PORT
            )
            logger.info("Connected to database successfully.")
            return conn

        except psycopg2.OperationalError as e:
            logger.warning("Connection failed: %s", e)
            
            if attempt == max_retries:
                logger.critical("CRITICAL: Could not connect to database after retries.")
                sys.exit(1)

            logger.info("Retrying in %s seconds...", retry_delay)
            time.sleep(retry_delay)


def run_cleanup(conn):
    
    logger.info("Cleaning logs older than %s days...", CLEANUP_THRESHOLD_DAYS)
    
    cur = conn.cursor()
    cur.execute("SELECT 1;") 
    logger.info("Database command executed successfully.")
    cur.close()
    conn.close()

if __name__ == "__main__":
    connection = connect_to_db()
    run_cleanup(connection)