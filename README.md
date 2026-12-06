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


