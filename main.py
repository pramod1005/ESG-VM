from agents.file_agent import process_files
from services.reprocessing_engine import (
    process_reprocessing_requests
)

process_files()

process_reprocessing_requests()