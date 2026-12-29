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

In Assignment 1, I provided only the abstracts of the research papers to the LLM. In this assignment, I extended the same project using RAG to understand whether retrieving evidence from the full papers helps the model identify scientific disagreements more accurately.

I reused the same three paper pairs and gold labels. Both prompting strategies in Assignment 1 achieved the same accuracy, but I selected the structured prompt because it provides a clear approach to comparing claims, methods and results.

### Experimental Setup

- PDF parser: PyMuPDF 1.26.6
- Research papers: 6
- Total PDF pages: 66
- Total chunks: 595
- Chunk size: 120 words
- Chunk overlap: 25 words
- Embedding model: all-MiniLM-L6-v2
- Embedding dimensions: 384
- Vector database: ChromaDB 1.5.9
- Similarity measure: Cosine similarity
- Generation model: Gemini 3.5 Flash Lite
- Temperature: 0.0

### Retrieval Strategies

- Baseline retrieval: 4 passages from each paper (8 in total).
- Wider retrieval: 8 passages from each paper (16 in total).
- Focused retrieval: Paper-specific search queries with additional neighbouring chunks from the same section.

The purpose of testing different retrieval strategies was to understand whether increasing the retrieved context or improving the search query helps the model find more relevant evidence.

### Project Structure

- `rag.py` - PDF extraction, chunking, embedding, indexing and retrieval.
- `resume_gemini.py` - Generates predictions using the retrieved passages.
- `evaluate_rag.py` - Compares predictions with the gold labels.
- `rag_results/` - Stores predictions, retrieval details and evaluation results.
- `requirements-rag.txt` - Required Python libraries.
- `rag_runs/` - Stores the local vector database and retrieved passages. This folder is excluded from GitHub.

### Running the Project

Place the six full research papers in the `Data/` folder using the corresponding paper pair names.

The paper sources are:

- Pair 1: [Paper A](https://aclanthology.org/N19-1357.pdf), [Paper B](https://aclanthology.org/D19-1002.pdf).
- Pair 2: [Paper A](https://hexiangnan.github.io/papers/www17-ncf.pdf), [Paper B](https://paolocremonesi.faculty.polimi.it/wp-content/uploads/2020/02/1907.06902.pdf).
- Pair 3: [Paper A](https://doi.org/10.1037/0022-3514.54.5.768), [Paper B](https://doi.org/10.1177/1745691616674458).

Create a `.env` file and add your Gemini API key.

```text
GEMINI_API_KEY=your_api_key_here
```

Install the required libraries:

```powershell
python -m pip install -r requirements-rag.txt
```

Extract, index and retrieve the relevant passages:

```powershell
python rag.py --retrieve-only
```

Generate the predictions:

```powershell
python resume_gemini.py
```

Evaluate the results:

```powershell
python evaluate_rag.py --bundle
```

If an API request fails, the generation program can be restarted without repeating the completed experiments.

The API key, original PDFs and private citation review bundle are not included in the repository.

### Results

Assignment 1 (Structured prompting): 33.3% conflict-type accuracy.

Assignment 2 (Baseline RAG): 66.7% conflict-type accuracy.

Assignment 2 (Wider RAG): 66.7% conflict-type accuracy.

Main conflicting claims identified correctly: 3 out of 3 pairs in both RAG settings.

Supported citation references: 26 out of 29 (89.7%), based on a ChatGPT-assisted citation review.

### Observations

- Pair 1 was classified correctly using RAG, whereas the model selected an incorrect conflict type in Assignment 1.
- Pair 2 remained difficult to classify. Although the model understood the disagreement, it selected contradictory results instead of methodological disagreement.
- Pair 3 was classified correctly in both assignments.
- Increasing the number of retrieved passages from 8 to 16 did not improve conflict-type accuracy.
- Focused retrieval helped recover more specific numerical evidence from the papers.
- Three generated explanations contained statements without supporting citations. I learned that providing references does not automatically guarantee that every statement is supported.

### Limitations and Learning

I initially attempted to use Gemini 3.8 Flash, but repeated API availability errors interrupted the experiments. I switched to Gemini 3.5 Flash Lite and completed all six baseline and wider retrieval experiments.

The focused retrieval was completed, but its generation experiments could not be completed due to API availability issues.

Since the Gemini model changed between the two assignments, the improvement in accuracy cannot be attributed entirely to RAG.

Through this assignment, I gained a better understanding of document chunking, embeddings, vector databases, semantic retrieval and the importance of verifying generated citations.

ChatGPT assisted with implementation, debugging, citation review and documentation. I executed the Gemini experiments locally.

The detailed comparison and failure analysis are available in the Assignment 2 report.