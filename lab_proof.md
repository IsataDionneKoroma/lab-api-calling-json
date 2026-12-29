# Lab M1.06 — API Calling with JSON

**Student:** Isata Dionne Koroma
**Programme:** Ironhack AI Consulting & Integration
**Date:** 30 December 2026

## 1. Lab Goal

The goal of this lab is to extend the previous ChatGPT
product listing generator with reliable JSON input
validation, API processing, output validation,
structured error handling and batch processing.

The application uses Pydantic to validate incoming
product information before making API requests and
to validate generated listings before accepting them.

## 2. Implementation

| File                                       | Purpose                            |
| ------------------------------------------ | ---------------------------------- |
| [pydantic_basics.py](pydantic_basics.py)   | Basic Pydantic validation          |
| [models.py](models.py)                     | Input and output validation models |
| [validate_json.py](validate_json.py)       | JSON loading and error handling    |
| [create_prompt.py](create_prompt.py)       | JSON-based prompt construction     |
| [generate_listing.py](generate_listing.py) | OpenAI API integration             |
| [run_listing.py](run_listing.py)           | Live single-request workflow       |
| [batch_processing.py](batch_processing.py) | Multiple-request processing        |
| [client_handler.py](client_handler.py)     | Reusable client request handler    |
| [requirements.txt](requirements.txt)       | Dependency versions                |

## 3. Validation Rules

### Input validation

- Product name must contain letters and cannot be empty.
- Price must be numeric, finite and greater than zero.
- Category, article type and colour are required.
- Additional information is optional.
- Unexpected fields are rejected.
- Incorrect data types are rejected.

### Output validation

- Title: 1–60 characters.
- Description: 150–200 words.
- Features: 5–7 non-empty strings.
- SEO keywords: 10–15 non-empty, comma-separated keywords.

## 4. Live Run and Evidence

Command:

```bash
python run_listing.py data/valid_product.json
```

Input:

[Valid product JSON](data/valid_product.json)

The request contains a blue cotton T-shirt priced at
19.99, including its category, article type and
additional product information.

Model used: gpt-4o-mini.

The live API response passed output validation and
was saved to the following file:

[Final live output](outputs/live_listing.json)

### Verified output metrics

| Validation rule    | Actual result | Status |
| ------------------ | ------------: | ------ |
| Title length       | 49 characters | PASS   |
| Description length |     175 words | PASS   |
| Product features   |             7 | PASS   |
| SEO keywords       |            10 | PASS   |

## 5. Error Handling and Troubleshooting

During live testing, the API generated a description
containing only 95 words.

Pydantic rejected the response because the required
description length was 150–200 words.

The prompt was improved by specifying three paragraphs,
a target of approximately 180 words and explicit
word-count instructions.

The subsequent live response contained 175 words
and passed validation.

The original validation rules were retained.

Other tested errors included:

- Missing required fields.
- Incorrect data types.
- Negative prices.
- Empty product names.
- Unexpected fields.
- Malformed JSON.
- Missing files.
- Invalid and empty API responses.
- Simulated API exceptions.

The malformed JSON file is intentionally invalid.

## 6. Batch Processing

Input dataset:

[Batch products](data/batch_products.json)

The offline batch test used four requests:
two valid and two invalid.

| Scenario              | Total | Successful | Failed |
| --------------------- | ----: | ---------: | -----: |
| Mixed batch           |     4 |          2 |      2 |
| Simulated API failure |     4 |          1 |      3 |

The application continued processing subsequent
requests after individual failures.

Evidence:

- [Batch mock results](outputs/batch_mock_results.json)
- [Batch failure results](outputs/batch_failure_results.json)

These tests used simulated API responses and did
not make live API requests.

## 7. Client Request Handler

The reusable handle_client_request() function validates
input, processes valid requests, validates API output
and returns a consistent response structure.

Response fields:

- success
- data
- error_type
- errors

The same handler is reused in batch processing.

All five client handler checks passed.

[Client handler test results](outputs/client_handler_results.json)

## 8. Testing and Reproducibility

Environment: Python 3.11.13.

Install the documented dependencies in a suitable
Python environment using:

```bash
python -m pip install -r requirements.txt
```

For live testing, create a local .env file based
on .env.example and configure an OpenAI API key.

The actual .env file is excluded from Git.

### Offline regression tests

Run from the repository root:

```bash
python pydantic_basics.py
python test_models.py
python validate_json.py
python test_api_integration.py
python test_batch_processing.py
python test_client_handler.py
```

The complete chained test suite finished with:

```text
Test suite exit status: 0
```

Dependency verification returned:

```text
No broken requirements found.
```

The test files reuse synthetic data and the saved
live listing. No live API calls are required for
these offline tests.

Installation in a completely fresh environment
has not yet been independently verified.

## 9. Limitations

Pydantic verifies data types, structure and defined
business rules. It does not guarantee factual accuracy.

The live listing included claims about softness,
breathability and durability that were not explicitly
provided by the client. A currency was also assumed.

Additional factual verification and human review
would be necessary before publishing listings.

API exceptions were simulated during offline tests.
Live network outage and retry behaviour were not tested.

## 10. Learning Reflection

This lab demonstrates the importance of validating
data before and after AI processing.

Pydantic reduces manual validation code and provides
structured feedback when business rules are violated.

Early validation prevents unnecessary API requests,
reduces processing costs and improves reliability.

Batch processing and structured exception handling
allow individual requests to fail without stopping
the entire workflow.

These principles are also relevant to healthcare AI
integration, where valid structure must not be confused
with clinically accurate information.

## 11. Reusable Rule for Future Labs

Always validate incoming data before API processing
and independently validate generated output before
accepting or forwarding it.

Never weaken validation rules simply to accommodate
incorrect AI-generated responses.

Keep API credentials outside version control.

## 12. Development Environment

- Operating system: macOS.
- Development environment: Visual Studio Code.
- Environment manager: Anaconda.
- Conda environment: ai-consulting.
- Python version: 3.11.13.
- Pydantic version: 2.14.4.
- OpenAI SDK version: 3.65.0.
- python-dotenv version: 1.2.4.

The existing environment was inspected before installing
additional packages. All required dependencies were
already available and compatible according to pip check.

No unnecessary package installations were performed.

## 13. Development and Troubleshooting History

| Problem                         | Cause                                                                 | Resolution                                                       |
| ------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Python interpreter mismatch     | VS Code selected Python 3.9.6 instead of the active Conda environment | Selected ai-consulting Python 3.11.13                            |
| NameError in SimpleProduct      | Product instance was created inside its class definition              | Corrected Python indentation                                     |
| zsh no matches found            | A Python dictionary expression was entered into the shell             | Distinguished terminal commands from Python expressions          |
| Malformed JSON                  | Intentionally missing comma                                           | Handled JSONDecodeError separately                               |
| ImportError in batch processing | Python code was accidentally pasted into the JSON dataset             | Moved the code into batch_processing.py                          |
| API key not initially loaded    | Credentials were not configured in the new repository                 | Reused the existing key through a protected local .env file      |
| API output validation failure   | Generated description contained only 95 words                         | Improved prompt structure; subsequent output contained 175 words |

## 14. Security and API Cost Management

The repository uses a local .env file for credentials
and a public .env.example containing only a placeholder.

The .gitignore excludes credentials, Python cache files,
local editor settings and virtual environments.

The .env file permissions were restricted.

The API client was configured with:

- Model: gpt-4o-mini.
- Request timeout: 30 seconds.
- Maximum automatic retries: 2.
- Maximum completion tokens: 800 per attempt.

Invalid requests are rejected before reaching the API.

Mock testing was used extensively to avoid unnecessary
API costs.

Actual API charges and token consumption were not
independently measured in this lab.

## 15. Learning Reflection — Six Questions

### 1. Data Validation

Validation prevents incomplete, incorrect or unexpected
data from entering downstream processing. It reduces
unnecessary API requests and improves reliability.

### 2. Pydantic

Pydantic provides declarative validation rules,
automatic type checking, custom validators and
structured error messages.

This reduces repetitive manual validation code.

### 3. Error Handling

Specific validation errors identify which fields failed
and why. Detailed error handling helped identify the
95-word description problem during live testing.

### 4. Type Safety

Python type hints describe expected data types.
Pydantic enforces the declared types and validation
constraints at runtime.

### 5. API Design

Validation improves reliability by rejecting invalid
requests before processing and checking generated
responses before forwarding them.

Consistent response structures also simplify
integration with downstream applications.

### 6. Best Practices

The most useful patterns demonstrated were:

- Validate early.
- Independently validate AI output.
- Separate validation from processing logic.
- Use reusable request handlers.
- Return structured error responses.
- Isolate individual batch failures.
- Use mock tests before live requests.
- Protect credentials.
- Document actual failures and limitations.

## 16. Healthcare AI Consulting Relevance

The same validation architecture can be adapted to
healthcare AI integration workflows, such as anonymous
patient feedback processing and structured clinical
information exchange.

However, JSON schema compliance does not establish
clinical correctness, patient safety or regulatory
compliance.

Additional domain-specific validation, human oversight
and governance would be required.

## 17. Rubric Self-Assessment

| Criterion                          | Supporting evidence               |
| ---------------------------------- | --------------------------------- |
| 1. JSON schema validation          | models.py and JSON test files     |
| 2. Pydantic validation             | pydantic_basics.py                |
| 3. Structured data models          | ProductRequest and ProductListing |
| 4. API request validation          | client_handler.py                 |
| 5. Graceful error handling         | validate_json.py                  |
| 6. API integration                 | generate_listing.py               |
| 7. Complete validation workflow    | run_listing.py                    |
| 8. Product models                  | models.py                         |
| 9. JSON input validation           | validate_json.py                  |
| 10. Validation error handling      | test_models.py                    |
| 11. Validation with API processing | test_api_integration.py           |
| 12. End-to-end processing          | outputs/live_listing.json         |
| 13. Pydantic setup                 | pydantic_basics.py                |
| 14. Product data models            | models.py                         |
| 15. JSON file validation           | data/ and validate_json.py        |
| 16. ChatGPT integration            | generate_listing.py               |
| 17. Multiple requests              | test_batch_processing.py          |
| 18. Client request handler         | test_client_handler.py            |

All 18 core criteria are addressed in this
self-assessment. Official grading remains subject
to the Ironhack review process.
