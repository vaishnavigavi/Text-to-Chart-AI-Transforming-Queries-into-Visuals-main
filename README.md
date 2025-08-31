# Text-to-Chart AI: Transforming Queries into Visuals

An innovative AI-powered application that converts natural language queries into SQL and generates beautiful data visualizations.

![Project Demo](Project.gif)

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd text-to-chart-ai
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database**
   ```bash
   python setup_database.py
   ```

5. **Configure your API key**
   - Open `sql_db.py`
   - Replace `'Your API Key'` with your actual Google Gemini API key
   - Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

6. **Run the application**
   ```bash
   streamlit run sql_db.py
   ```

### Usage Examples

Try asking questions like:
- "How many companies are in each city?"
- "What are the most common job titles?"
- "Which companies have the most job openings?"
- "What percentage of jobs are full-time vs contract?"

# Overview

The "Text-to-Data Retrieval and Insightful Chart Generation" project is a cutting-edge application designed to revolutionize the way organizations interact with data. By combining the capabilities of advanced natural language processing (NLP) with dynamic data visualization, this solution enables both technical and non-technical users to seamlessly query and analyze data through simple English text inputs. This project is built on a foundation of modern AI technologies, providing an intuitive interface that democratizes data analysis and empowers users to derive meaningful insights without the need for coding or specialized database knowledge.

# Key Features:

## 1. Natural Language Processing (NLP):

* Utilizes Google's Gemini large language model to interpret natural language queries.
* Translates user inputted questions into precise SQL queries, eliminating the barrier of SQL syntax knowledge and making complex data queries accessible to all users.
  
## 2. Dynamic Data Visualization:

* Integrates Plotly Express to automatically generate compelling, insightful charts from the SQL query results.
* Provides a range of visualization options (bar, line, pie charts) tailored to best represent the data's story, enhancing the interpretability and presentation of insights.
  
## 3. User-Friendly Interface:

* Developed using Streamlit, the interface is clean, straightforward, and easy to navigate, ensuring a smooth user experience.
* Allows users to simply type their queries and instantly view both the raw data results and their graphical representations on the same platform.

# Technical Workflow:

## 1. Query Input:

* Users enter their data-related questions in natural language format into the application’s interface.
  
## 2. Query Interpretation and Transformation:

* The application processes the input using the Gemini large language model to convert the natural language question into a corresponding SQL query.
  
## 3. Data Retrieval:

* The generated SQL query is executed against a designated SQLite database, retrieving data based on the user’s question.
  
## 4. Visualization Generation:

* Based on the data retrieved, the application determines the most appropriate type of chart for visualization.
* Plotly Express is used to create dynamic charts that visually represent the data, making complex data patterns and insights easy to understand at a glance.
  
## 5. Result Presentation:

* Users are presented with both the SQL query and its results in tabular form, alongside the dynamic chart, on the Streamlit-powered interface. This allows for immediate assessment and interpretation of the data.
  
# Benefits:

* **Accessibility:** Makes advanced data querying and analysis accessible to users without technical expertise, fostering a data-driven culture across various organizational levels.
* **Efficiency:** Streamlines the data analysis process by automating the conversion of natural language into SQL queries and visual representations, saving time and reducing complexity.
* **Insightful:** Enhances decision-making by providing clear, actionable insights through visually appealing and easy-to-understand charts.
* **Empowerment:** Encourages self-service analytics among users, promoting curiosity and independent data exploration.
  
# Use Cases:

* **Business Intelligence:** Rapidly answer questions about sales trends, customer demographics, and market conditions to drive strategic decisions.
* **Human Resources:** Analyze workforce data to better understand employee distribution, performance metrics, and to aid in recruitment planning.
* **Operational Efficiency:** Identify process bottlenecks and areas for improvement by visualizing workflow data.
* **Financial Analysis:** Track financial performance, including revenue growth and cost management, to aid in financial planning and budgeting.
  
# Conclusion:

The "Text-to-Data Retrieval and Insightful Chart Generation" project represents a leap forward in making data analytics more intuitive and accessible. By leveraging powerful AI for natural language processing and sophisticated data visualization techniques, this solution stands out as a pivotal tool for organizations aiming to enhance their data-driven decision-making capabilities.
