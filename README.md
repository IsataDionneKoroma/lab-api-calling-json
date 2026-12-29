# API Calling with JSON

This repository contains everything you need for this lab.

## Files

- [`instructions.md`](./instructions.md) — the lab instructions
- [`rubric.md`](./rubric.md) — how your submission is graded; this is what the AI reviewer checks your PR against

## How to complete this lab

1. **Fork** this repository.
2. Do the work described in `instructions.md`, committing to your fork.
3. Open a **pull request** back into this repository.
4. You'll receive **AI feedback** on your PR based on `rubric.md`. Address any blocking feedback and push updates to the same PR.

## Submission hygiene

- Keep this repository scoped to this lab only — no unrelated projects or personal files.
- Use clear, descriptive filenames.
- Remove secrets, API keys, and tokens before committing.

---

## Student Implementation — Lab M1.06

**Author:** Isata Dionne Koroma

### Project Overview

A Python-based product listing generator that integrates
JSON validation, Pydantic models, the OpenAI API,
structured error handling and batch processing.

### Architecture

```mermaid
flowchart TD
    A[Client JSON Request] --> B[Pydantic Input Validation]
    B -->|Invalid| C[Structured Error Response]
    B -->|Valid| D[Prompt Construction]
    D --> E[OpenAI API]
    E --> F[Pydantic Output Validation]
    F -->|Invalid| C
    F -->|Valid| G[Validated JSON Response]
    E -->|API Failure| C
```

### Technologies

- Python 3.11.13
- Pydantic
- OpenAI API
- python-dotenv
- JSON
- unittest.mock
- Git and GitHub

### Installation

Use a suitable Python environment and install the
documented dependencies:

```bash
python -m pip install -r requirements.txt
```

For live API processing, create a local .env file
based on .env.example and configure an OpenAI API key.

Never commit the actual .env file.

### Run Offline Tests

```bash
python pydantic_basics.py
python test_models.py
python validate_json.py
python test_api_integration.py
python test_batch_processing.py
python test_client_handler.py
```

These tests do not require live API requests.
The client handler test replays the saved live listing.

### Run Live API Processing

```bash
python run_listing.py data/valid_product.json
```

This command makes a real OpenAI API request and
may incur API charges.

### Verified Results

- All six core practical lab steps implemented.
- Complete offline test suite finished with exit status 0.
- Live output passed all four structural validation rules.
- Mixed batch: two successful, two rejected requests.
- Simulated API failure: batch continued processing.
- All five client request handler checks passed.

### Evidence and Documentation

- [Complete lab proof](lab_proof.md)
- [Live API output](outputs/live_listing.json)
- [Batch processing results](outputs/batch_mock_results.json)
- [Batch resilience results](outputs/batch_failure_results.json)
- [Client handler results](outputs/client_handler_results.json)

### Limitations

Structural validation does not guarantee factual accuracy.
Generated product claims require independent verification.

Batch resilience was tested using simulated API responses.

The malformed JSON test fixture is intentionally invalid.

### Status

Core implementation and testing completed.
