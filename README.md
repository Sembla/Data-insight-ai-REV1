# 📊 Data Insight AI

> 💡 AI-powered data analysis assistant that enables users to explore datasets using natural language queries.

An intelligent data analysis application that combines dashboards, KPIs and AI to help users understand data and make decisions faster.

## 🎯 Objective

Demonstrate a practical AI application for data exploration, combining business metrics, visualization and natural language interaction.

## 🧠 About the Project

The system loads a sales dataset, calculates KPIs and allows users to ask questions such as:

* Which category generates the highest revenue?
* Which region performs best?
* What is the average ticket value?
* What is the total revenue?

The application supports two modes:

* **Local Mode**: rule-based responses
* **OpenAI Mode**: LLM-generated responses based on filtered data

## ⚙️ Tech Stack

* Python
* Streamlit
* Pandas
* python-dotenv
* OpenAI API

## 📂 Project Structure

```bash
data-insight-ai/
├── app.py
├── insights.py
├── requirements.txt
├── .env.example
├── README.md
└── data/
    └── vendas.csv
```

## ▶️ Running the Project

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file based on `.env.example`.

### 3. Run the application

```bash
streamlit run app.py
```

## 🔐 Environment Variables

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## 💼 Use Cases

* Business Intelligence with AI
* Natural Language Data Exploration
* Explainable Dashboards
* Decision Support
* AI assistants for business teams

## 📊 Example Questions

* Which category sells the most?
* Which region has the highest revenue?
* What is the average ticket?
* What is the total revenue?

## 🚀 Future Improvements

* Integration with vector databases (FAISS / Pinecone)
* Semantic embeddings for better query understanding
* Cloud deployment (AWS / Azure / GCP)
* Real-time data integration
* Forecasting and advanced analytics

## 👨‍💻 Author

**Henrique Sembla**  
🔗 GitHub: https://github.com/Sembla  
📍 São Paulo – Brazil  

AI and data enthusiast focused on building real-world intelligent solutions.
