# Morse Code Converter API

A simple Django REST API application that converts text to Morse code. Perfect for learning Morse code or integrating Morse code functionality into your applications.

## Features

- **Text to Morse Code Conversion**: Convert any text string to its Morse code representation
- **Input Validation**: Validates input to ensure only supported characters are processed
- **Support for Multiple Character Types**: Handles letters, numbers, and basic punctuation
- **RESTful API**: Simple POST endpoint for easy integration

## Requirements

- Python 3.8+
- Django 5.2+
- Django REST Framework

## Installation

1. Install dependencies:

```bash
pip install django djangorestframework
```

2. Add the app to your Django project's `INSTALLED_APPS` in `settings.py`:

```python
INSTALLED_APPS = [
    # ... other apps
    'morse_code',
]
```

3. Include the app URLs in your main `urls.py`:

```python
urlpatterns = [
    # ... other patterns
    path('api/morse-code/', include('morse_code.urls')),
]
```

## API Endpoint

### Convert Text to Morse Code

**Endpoint:** `POST /api/morse-code/convert/`

**Request Body:**

```json
{
  "text": "Hello World"
}
```

**Response:**

```json
{
  "morse_text": ".... . .-.. .-.. ---  .-- --- .-. .-.. -.."
}
```

**Example using curl:**

```bash
curl -X POST http://localhost:8000/api/morse-code/convert/ \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello World"}'
```

**Example using Python:**

```python
import requests

response = requests.post(
    'http://localhost:8000/api/morse-code/convert/',
    json={'text': 'Hello World'}
)
print(response.json())
# Output: {"morse_text": ".... . .-.. .-.. ---  .-- --- .-. .-.. -.."}
```

## Supported Characters

The converter supports:

- **Letters**: A-Z (case-insensitive)
- **Numbers**: 0-9
- **Punctuation**: `.` (period), `,` (comma), `?` (question mark), `!` (exclamation mark), `@` (at symbol)
- **Spaces**: Preserved between words

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful conversion
- `400 Bad Request`: Invalid input (empty text or unsupported characters)

**Error Response Example:**

```json
{
  "error": "Input contains invalid characters. Only letters, numbers, and basic punctuation are allowed."
}
```

## Project Structure

```
morse_code/
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
├── urls.py
├── views.py
└── utils/
    └── game_handler.py
```

## Morse Code Reference

The converter uses standard International Morse Code:

- **A**: `.-`
- **B**: `-...`
- **C**: `-.-.`
- **D**: `-..`
- **E**: `.`
- **F**: `..-.`
- **G**: `--.`
- **H**: `....`
- **I**: `..`
- **J**: `.---`
- **K**: `-.-`
- **L**: `.-..`
- **M**: `--`
- **N**: `-.`
- **O**: `---`
- **P**: `.--.`
- **Q**: `--.-`
- **R**: `.-.`
- **S**: `...`
- **T**: `-`
- **U**: `..-`
- **V**: `...-`
- **W**: `.--`
- **X**: `-..-`
- **Y**: `-.--`
- **Z**: `--..`

## Use Cases

- Educational tools for learning Morse code
- Communication systems requiring Morse code
- Integration with hardware projects (Arduino, Raspberry Pi)
- Historical or military-themed applications
- Accessibility tools

## License

This project is part of a portfolio collection.
