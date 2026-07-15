# ESG News Analyzer

An AI-powered Agentic Platform for automated ESG news extraction, multilingual processing, and ESG insight generation using Google's Gemini Batch API.

## Overview

ESG News Analyzer is an Agentic AI platform that automates the complete processing of ESG (Environmental, Social, and Governance) news articles.

The platform accepts Excel files containing ESG news URLs, extracts the article content, translates multilingual articles into English, generates ESG insights using Google's Gemini Batch API, and updates the original Excel file with structured ESG information.

The entire workflow is automated, requiring minimal human intervention while ensuring scalable, cost-efficient processing of thousands of articles.

## Features

- Automatic Excel file processing
- URL validation
- Web article extraction
- Multilingual article support
- Automatic translation to English
- ESG Headline Generation
- ESG Summary Generation
- ESG Impact Classification
- Gemini Batch API Integration
- Prompt Version Management
- QA Feedback System
- Reprocessing Engine
- Processing Logs
- Automated File Management

## Tech Stack

### Backend

- Python
- FastAPI

### Frontend

- React.js

### AI

- Google Gemini 2.5 Flash Batch API

### Cloud

- Google Drive API

### Libraries

- pandas
- openpyxl
- google-genai
- google-api-python-client
- SQLAlchemy

## Workflow

1. Upload an Excel file containing ESG article URLs into the Input Folder.
2. The system validates each URL.
3. Articles are extracted from the web.
4. Language detection is performed.
5. Non-English articles are translated.
6. Articles are grouped into Gemini Batch requests.
7. Gemini generates:
   - ESG Headline
   - ESG Summary
   - ESG Impact
8. Results are parsed.
9. The Excel file is updated.
10. Processed files are moved to the output directory.
11. The Input files are moved into the done folder after processing , to keep a trcak of which has been processed


## Installation

git clone https://github.com/pramod1005/ESG_BatchAPI.git

cd esg-news-analyzer

pip install -r requirements.txt

## Future Improvements 

## Future Enhancements

- Azure Blob Storage integration
- Email notifications
- Kubernetes deployment
- Dashboard analytics
- User authentication
- Automated monitoring

## Contributors 


Kakumanu Srinivas Pramod 