# Data Quality Pipeline

A REST API that receives a CSV file and returns a quality score from 0 to 100 based on the content. The score decreases as empty cells and duplicate rows are found.

**Live demo:** https://data-quality-pipeline.onrender.com

> Note: the server may take up to 60 seconds to respond on the first request (free tier cold start).

---

## Stack

- **Python** / **Flask** — API framework
- **PostgreSQL** — database (hosted on Neon)
- **SQLAlchemy** — ORM
- **pandas** — CSV processing and quality analysis
- **Render** — deployment

---

## Endpoints

### POST /upload
Upload a CSV file for quality analysis.

**Request:** `multipart/form-data` with a `file` field containing the CSV.

**Response:**
```json
{
  "id": "20f5f26f-fc85-4874-b615-66dca3ce12a5",
  "score": 87.5,
  "issues": [
    "8.33% of cells are empty",
    "4.17% of rows are duplicated"
  ]
}
```

---

### GET /runs
List all analysis runs, ordered by most recent first.

**Response:**
```json
[
  {
    "id": "20f5f26f-fc85-4874-b615-66dca3ce12a5",
    "filename": "sales_report.csv",
    "row_count": 6,
    "score": 87.5,
    "created_at": "2026-07-11T10:27:41.669032"
  }
]
```

---

### GET /runs/\<id\>
Get the full details of a specific run, including quality metrics.

**Response:**
```json
{
  "id": "20f5f26f-fc85-4874-b615-66dca3ce12a5",
  "filename": "sales_report.csv",
  "row_count": 6,
  "score": 87.5,
  "created_at": "2026-07-11T10:27:41.669032",
  "null_pct": 8.33,
  "duplicate_pct": 4.17,
  "issues": [
    "8.33% of cells are empty",
    "4.17% of rows are duplicated"
  ]
}
```

---

## Running locally

```bash
# Clone the repository
git clone https://github.com/grey-pv/data-quality-pipeline
cd data-quality-pipeline

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
# Create a .env file with:
DATABASE_URL=your_postgresql_connection_string

# Run
python app.py
```

---

## Future improvements

- Delete runs via `DELETE /runs/<id>`
- Pagination on `GET /runs`
- Search by filename
- Additional quality checks (data type consistency, outlier detection)
