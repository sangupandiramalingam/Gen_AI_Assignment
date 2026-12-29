# Detecting Scientific Conflicts with Prompting

**Course:** Engineering with Generative AI
**Assignment:** Assignment 1 - Prompting

## 1. Project Overview

In this assignment, I explored how different prompting techniques can help an LLM identify scientific disagreements between research papers.

I selected three pairs of research papers, studied their findings and prepared gold labels for each pair. I implemented two prompting strategies using Python and the Google Gemini API to generate scientific conflict predictions.

## 2. Selected Paper Pairs

Pair 1: Attention as Explanation - Gold conflict type: definition_scope_mismatch

Pair 2: Neural Collaborative Filtering - Gold conflict type: methodological_disagreement

Pair 3: Facial Feedback Hypothesis - Gold conflict type: replication_failure

The bibliographic details, conflicting claims and supporting evidence are available in the respective gold-label JSON files.

## 3. Prompting Strategies

- **Zero-shot prompting:** Directly asks the LLM to identify and classify the scientific conflict.
- **Structured prompting:** Provides additional steps to guide the model in comparing the claims, methods and results of both papers.

Both strategies use the same abstracts, model, conflict categories and JSON output format.

## 4. Project Structure

## 4. Project Structure

- `Abstracts/` - Abstracts of six research papers.
- `Gold_Labels/` - Three reference JSON files.
- `Prompts/` - Zero-shot and Structured prompt templates.
- `outputs/` - Six formal JSON predictions.
- `preliminary_outputs/` - Initial testing output.
- `main.py` - Main Python program.
- `requirements.txt` - Required Python libraries.
- `.env.example` - API key configuration example.
- `.gitignore` - Files excluded from Git.
- `README.md` - Project documentation.


## 5. Installation and Setup

I developed and tested this project using Python 3.14.10 in Visual Studio Code.

Download or clone the repository and open its main folder in VS Code.

Create a virtual environment:

```powershell
    py -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run the following command and try activating again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Install the required libraries:

```powershell
python -m pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a reference and add your own Gemini API key.

```text
GEMINI_API_KEY=your_api_key_here
```

An API key can be obtained from [https://aistudio.google.com/](https://aistudio.google.com/).

## 6. Running the Program

Run the following command from the main project folder:

```powershell
python main.py
```

The program reads the abstracts, generates prompts using both strategies, sends them to Gemini and processes the returned responses.

The predictions are validated and saved as JSON files in the `outputs` folder.

### Experimental Settings

Model: gemini-3.8-flash

Temperature: 0.0

Number of paper pairs: 3

Prompting strategies: 2 (Zero-shot and Structured)

Total experiments: 6

Each JSON prediction contains three fields:

- `conflicting_claim`
- `conflict_type`
- `explanation`

Running the program again may overwrite existing output files. 
The generated answers may also vary between runs. 

## 7. Results and Observations

All six experiments were completed successfully,
and the predictions are stored in the outputs folder.

Both prompting strategies achieved the same conflict
type accuracy of 33.33%. The model identified the
main disagreements but struggled to distinguish
between similar conflict categories.

The detailed evaluation and failure analysis are
presented in the assignment report.


## 8. Assignment 2: Retrieval-Augmented Generation (RAG)

The same three paper pairs and gold labels from Assignment 1 are used here. The structured prompt was chosen because it tied with zero-shot in Assignment 1 and gave a clear comparison procedure. Instead of passing only abstracts, the new pipeline retrieves relevant full-paper passages and asks the model to cite them.

### RAG setup

- PDF parser: PyMuPDF 1.26.6 (six PDFs, 66 pages, 595 chunks).
- Chunk size: 120 words with 25-word overlap, within detected sections and PDF pages. Section detection is heuristic; page and chunk identifiers are retained.
- Embedding: all-MiniLM-L6-v2, 384 dimensions, using Chroma's ONNX embedding function.
- Vector store: persistent ChromaDB 1.5.9, cosine similarity, filtered separately by paper and pair.
- Baseline: four passages per paper. Wider retrieval: eight per paper. Focused retrieval: eight paper-specific seeds plus up to three consecutive chunks from the same section, with duplicates removed.
- Generation model: Gemini 3.8 Flash (`gemini-3.8-flash`), temperature 0.0, JSON output. The same model was used in Assignment 1. Every explanation statement is instructed to cite a retrieved passage; the manual audit checks the actual support.

### Run the RAG project

Use a separate clone or backup the submitted `rag_results/` first. The results are tied to the exact PDF editions and retrieval configuration in `manifest.json`. If using different editions, re-run the experiments and review the citations again. Python 3.12 was tested for A2.

Place the six full PDFs in `Data/`, named `Pair_1_Paper_A.pdf` through `Pair_3_Paper_B.pdf`, following the gold-label order. Do not upload the PDFs or the `.env` file to GitHub. The PDF sources used were:

- Pair 1: [Paper A](https://aclanthology.org/N19-1357.pdf), [Paper B](https://aclanthology.org/D19-1002.pdf).
- Pair 2: [Paper A](https://hexiangnan.github.io/papers/www17-ncf.pdf), [Paper B, author-hosted arXiv v3](https://paolocremonesi.faculty.polimi.it/wp-content/uploads/2020/02/1907.06902.pdf).
- Pair 3: the originally supplied PDFs, [Paper A DOI](https://doi.org/10.1037/0022-3514.54.5.768), [Paper B DOI](https://doi.org/10.1177/1745691616674458).

Create a local `.env` file with your own Gemini API key (`GEMINI_API_KEY=your_api_key_here`). Do not share or commit this file.

```powershell
python -m pip install -r requirements-rag.txt
python rag.py --retrieve-only
python resume_gemini.py
python evaluate_rag.py --bundle
```

The first command installs the required packages; the retrieval step downloads the embedding model if needed. `resume_gemini.py` sends the exact saved prompts to Gemini using its `generateContent` REST API (the same model and configuration as `rag.py`). Existing completed predictions are retained. The API may have rate limits or daily quota limits.

- `rag.py`: reads the full papers, chunks, embeds, indexes and retrieves text; also supports direct Gemini generation.
- `resume_gemini.py`: generates Gemini predictions from the saved evidence, allowing interrupted runs to continue without replacing completed results.
- `rag_results/`: predictions, retrieval metadata, corpus manifest, citation audit and comparison.
- `evaluate_rag.py`: checks exact labels, preserves reviewed citation assessments and creates a private review bundle. It does not automatically judge whether a scientific statement is correct.
- `rag_runs/`: local vector database and actual passage text; excluded from Git.

The citation audit was prepared with ChatGPT assistance by checking the generated statements against the retrieved PDF passages. It remains available for the student's own verification.

### Resume from the saved evidence

The private local-run package also contains the original nine retrieved evidence files and exact prompts in `rag_runs/cb65e7565a0c5da5/`. If you extracted this package into the existing Assignment 1 project, there is no need to re-index the PDFs before running Gemini. With your original Python venv active:

```powershell
python resume_gemini.py
python evaluate_rag.py --bundle
```

If a request fails, run `python resume_gemini.py` again after the service recovers. Already completed Gemini predictions are skipped. The private review bundle contains full retrieved passages and must not be committed.

### Results

Generation is pending in this Gemini-only package. The model metadata request succeeded; the generation attempt timed out and two retries returned HTTP 503. No Gemini predictions or evaluation scores are reported until real responses are obtained. The comparison with Assignment 1 will be updated after generation and citation review.
