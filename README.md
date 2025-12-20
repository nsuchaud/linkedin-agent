# 🤖 LinkedIn Content Agent

This agent generates weekly LinkedIn posts based on a list of links and learns your specific Tone of Voice.

## 🚀 Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your LLM API key:
    ```
    OPENAI_API_KEY=sk-...
    ```

## 📂 Data Inputs

The agent relies on local files to function. Please populate the `data/` folder:

1.  **Links**: Add your source links to `data/links.txt`.
    *   Format: One URL per line.
    *   Example:
        ```
        https://techcrunch.com/article1
        https://github.com/my-project
        ```

2.  **Tone of Voice**: Add samples of your writing to `data/samples/`.
    *   Format: `.txt` or `.md` files.
    *   Copy-paste your best previous LinkedIn posts here. The agent will read all files in this directory to understand your style.

## 🛠 Usage

**Generate Posts**:
```bash
python src/main.py --mode generate
```
This will read the links, apply the tone analysis, and save the output to `output/weekly_posts.md`.

**Analyze Data (Debug)**:
```bash
python src/main.py --mode analyze
```
