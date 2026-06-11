# 🧠 Sentiment Analyzer Using Chain of Thought (CoT)

AI-powered Sentiment Analysis using **Chain of Thought Prompting**, **LangChain**, and **Google Gemini** to generate explainable sentiment predictions with reasoning.

---

## 📌 Overview

Traditional sentiment analysis models generally predict whether a text is **Positive**, **Negative**, or **Neutral**, but they rarely explain **why** they reached that conclusion.

This project leverages **Chain of Thought (CoT) prompting** with **Google Gemini** through **LangChain** to perform **reasoning-based sentiment analysis**, producing both the sentiment classification and the logical explanation behind it.

Instead of acting like a black-box classifier, the model analyzes the text step-by-step before arriving at its final prediction, making the output more transparent and interpretable.

---

## 🚀 Features

- ✅ AI-powered sentiment classification
- ✅ Chain of Thought reasoning
- ✅ Explainable AI predictions
- ✅ Positive / Negative / Neutral classification
- ✅ Confidence-aware reasoning
- ✅ Structured output generation
- ✅ LangChain Prompt Engineering
- ✅ Google Gemini Integration
- ✅ Clean Streamlit User Interface
- ✅ Easy to customize prompts

---

# 🏗️ Project Architecture

```
                User Input
                     │
                     ▼
          Streamlit User Interface
                     │
                     ▼
          LangChain Prompt Template
                     │
                     ▼
       Chain of Thought Prompting
                     │
                     ▼
        Google Gemini LLM (Reasoning)
                     │
                     ▼
      Step-by-Step Sentiment Analysis
                     │
                     ▼
      Final Sentiment Classification
                     │
                     ▼
     Reasoning + Explanation Display
```

---

# ⚙️ Tech Stack

| Technology | Purpose |
|------------|----------------|
| Python | Core Programming |
| LangChain | LLM Orchestration |
| Google Gemini | Large Language Model |
| Streamlit | Web Application |
| Prompt Engineering | AI Reasoning |
| Chain of Thought | Explainable Inference |
| dotenv | Environment Variable Management |

---

# 📂 Project Structure

```
Sentiment-Analyzer-Using-COT/
│
├── app.py
├── model.py
├── prompt.py
├── parser.py
├── requirements.txt
├── .env
├── README.md
└── assets/
```

---

# 🧩 Workflow

## Step 1

User enters a sentence or paragraph.

Example:

```
The product quality is excellent, but customer support was disappointing.
```

↓

## Step 2

LangChain creates a carefully designed prompt using Chain of Thought reasoning.

Example Prompt:

```
Analyze the sentiment carefully.

Think step-by-step.

Identify positive statements.

Identify negative statements.

Determine which sentiment dominates.

Finally provide the overall sentiment.
```

↓

## Step 3

Google Gemini reasons through the text.

Instead of immediately predicting sentiment, it performs logical analysis.

Example reasoning:

```
The product quality is described as excellent.

This contributes positively.

Customer support is disappointing.

This contributes negatively.

Positive and negative sentiments both exist.

The negative experience affects customer satisfaction significantly.

Overall sentiment is Neutral with mixed emotions.
```

↓

## Step 4

The final structured response is generated.

```
Sentiment:
Neutral

Reason:

The review contains both positive and negative opinions.
While product quality is appreciated, poor customer support balances the sentiment.
```

---

# 💡 Why Chain of Thought?

Most sentiment analyzers work like:

```
Input
   │
   ▼
Prediction
```

There is no explanation.

---

Using Chain of Thought:

```
Input
   │
   ▼
Reason Step 1
   │
Reason Step 2
   │
Reason Step 3
   │
Reason Step 4
   │
   ▼
Final Prediction
```

This makes AI outputs more transparent and interpretable.

---

# 📊 Example

## Input

```
I absolutely love the design of this phone, but the battery drains too quickly.
```

---

## AI Reasoning

```
The user appreciates the phone design.

This indicates positive sentiment.

However, battery performance is criticized.

Battery life is an important usability factor.

The review expresses both satisfaction and dissatisfaction.

Overall sentiment is Neutral.
```

---

## Output

```
Sentiment:
Neutral

Explanation:

The review contains both positive and negative opinions.
The attractive design contributes positively, while poor battery performance contributes negatively.
Therefore, the overall sentiment is Neutral.
```

---

# 🎯 Applications

- Customer Review Analysis
- Product Feedback Analysis
- Social Media Monitoring
- Brand Reputation Management
- Opinion Mining
- Customer Support Automation
- Survey Analysis
- E-commerce Review Analysis
- Business Intelligence
- Explainable AI Systems

---

# 🧠 Chain of Thought Prompt Example

```
You are an expert sentiment analyst.

Analyze the given text carefully.

Think step-by-step before answering.

Identify positive indicators.

Identify negative indicators.

Determine the dominant emotion.

Provide a logical explanation.

Finally classify the sentiment as:

Positive

Negative

Neutral
```

---

# 🔥 Advantages

- Explainable predictions
- Better reasoning ability
- Reduced hallucinations
- Transparent AI
- Human-like analysis
- Easy prompt customization
- Business-friendly outputs
- Suitable for enterprise AI applications

---

# 📈 Future Enhancements

- Multi-language sentiment analysis
- Emotion detection
- Aspect-based sentiment analysis
- Sentiment score visualization
- Confidence score generation
- Batch document analysis
- PDF review analysis
- CSV upload support
- REST API integration
- Database storage
- Docker deployment
- Authentication system

---

# 🖥️ Installation

Clone the repository

```bash
git clone https://github.com/Vaibhav-9-9-9/Sentiment-Analyzer-Using-COT.git
```

Move into the project directory

```bash
cd Sentiment-Analyzer-Using-COT
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=your_api_key
```

Run the application

```bash
streamlit run app.py
```

---

# 📦 Requirements

- Python 3.10+
- LangChain
- langchain-google-genai
- Streamlit
- python-dotenv
- Pydantic

Install:

```bash
pip install -r requirements.txt
```

---

# 🎓 Learning Outcomes

This project demonstrates practical knowledge of:

- Large Language Models
- Prompt Engineering
- Chain of Thought Prompting
- LangChain Framework
- Google Gemini Integration
- Explainable AI
- Sentiment Analysis
- Output Parsing
- Structured AI Responses
- Streamlit Deployment

---

# 🤝 Contribution

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```
git checkout -b feature-name
```

3. Commit changes

```
git commit -m "Added new feature"
```

4. Push the branch

```
git push origin feature-name
```

5. Open a Pull Request

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support helps improve and expand open-source AI projects.

---
