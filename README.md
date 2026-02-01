# SVG Gridline Extraction API

This project exposes a FastAPI endpoint that parses an SVG file and extracts gridline information in a structured JSON format.

## Objective
- Parse an SVG file
- Identify horizontal and vertical gridlines
- Return gridline data via a REST API

## Tech Stack
- Python
- FastAPI
- lxml

## API Endpoint

### POST /gridlines

**Description:**  
Uploads an SVG file and returns extracted gridlines.

**Request:**
- Content-Type: multipart/form-data
- Field name: `file`
- File type: `.svg`

**Response Format:**
```json
{
  "gridlines": [
    {
      "label": null,
      "orientation": "H",
      "coordinate": 412.08
    },
    {
      "label": null,
      "orientation": "V",
      "coordinate": 181.68
    }
  ]
}
