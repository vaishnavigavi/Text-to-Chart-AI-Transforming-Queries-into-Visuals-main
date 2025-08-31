import sqlite3
import pandas as pd

def create_sample_database():
    """Create a sample database with Companies, Jobs, and Salaries tables"""
    
    # Connect to the database (creates it if it doesn't exist)
    conn = sqlite3.connect('Job_Postings.db')
    cursor = conn.cursor()
    
    # Create Companies table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Companies (
            company_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            city TEXT,
            company_size INTEGER
        )
    ''')
    
    # Create Jobs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Jobs (
            job_id INTEGER PRIMARY KEY,
            company_id INTEGER,
            title TEXT,
            formatted_work_type TEXT,
            FOREIGN KEY (company_id) REFERENCES Companies (company_id)
        )
    ''')
    
    # Create Salaries table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Salaries (
            salary_id INTEGER PRIMARY KEY,
            job_id INTEGER,
            salary_range TEXT,
            currency TEXT,
            FOREIGN KEY (job_id) REFERENCES Jobs (job_id)
        )
    ''')
    
    # Insert sample data for Companies
    companies_data = [
        (1, 'TechCorp', 'San Francisco', 1000),
        (2, 'DataSoft', 'New York', 500),
        (3, 'CloudTech', 'Seattle', 750),
        (4, 'AI Solutions', 'Austin', 300),
        (5, 'WebDev Inc', 'Boston', 200),
        (6, 'MobileFirst', 'Los Angeles', 400),
        (7, 'CyberSec Pro', 'Chicago', 150),
        (8, 'FinTech Global', 'Miami', 600),
        (9, 'HealthTech', 'Denver', 250),
        (10, 'EduTech', 'Portland', 180)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO Companies VALUES (?, ?, ?, ?)', companies_data)
    
    # Insert sample data for Jobs
    jobs_data = [
        (1, 1, 'Senior Software Engineer', 'Full-time'),
        (2, 1, 'Data Scientist', 'Full-time'),
        (3, 2, 'Frontend Developer', 'Contract'),
        (4, 2, 'Backend Developer', 'Full-time'),
        (5, 3, 'DevOps Engineer', 'Full-time'),
        (6, 3, 'Cloud Architect', 'Part-time'),
        (7, 4, 'ML Engineer', 'Full-time'),
        (8, 4, 'AI Researcher', 'Full-time'),
        (9, 5, 'UI/UX Designer', 'Contract'),
        (10, 5, 'Product Manager', 'Full-time'),
        (11, 6, 'Mobile Developer', 'Full-time'),
        (12, 6, 'iOS Developer', 'Contract'),
        (13, 7, 'Security Analyst', 'Full-time'),
        (14, 7, 'Penetration Tester', 'Contract'),
        (15, 8, 'Financial Analyst', 'Full-time'),
        (16, 8, 'Risk Manager', 'Full-time'),
        (17, 9, 'Healthcare Data Analyst', 'Full-time'),
        (18, 9, 'Clinical Research Coordinator', 'Part-time'),
        (19, 10, 'Educational Technologist', 'Full-time'),
        (20, 10, 'Learning Experience Designer', 'Contract')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO Jobs VALUES (?, ?, ?, ?)', jobs_data)
    
    # Insert sample data for Salaries
    salaries_data = [
        (1, 1, '120000-150000', 'USD'),
        (2, 2, '130000-160000', 'USD'),
        (3, 3, '80000-100000', 'USD'),
        (4, 4, '90000-120000', 'USD'),
        (5, 5, '110000-140000', 'USD'),
        (6, 6, '140000-180000', 'USD'),
        (7, 7, '125000-155000', 'USD'),
        (8, 8, '135000-165000', 'USD'),
        (9, 9, '70000-90000', 'USD'),
        (10, 10, '100000-130000', 'USD'),
        (11, 11, '95000-120000', 'USD'),
        (12, 12, '85000-110000', 'USD'),
        (13, 13, '90000-115000', 'USD'),
        (14, 14, '100000-125000', 'USD'),
        (15, 15, '80000-100000', 'USD'),
        (16, 16, '95000-120000', 'USD'),
        (17, 17, '75000-95000', 'USD'),
        (18, 18, '60000-80000', 'USD'),
        (19, 19, '70000-90000', 'USD'),
        (20, 20, '80000-100000', 'USD')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO Salaries VALUES (?, ?, ?, ?)', salaries_data)
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print("Sample database 'Job_Postings.db' created successfully!")
    print("Tables created: Companies, Jobs, Salaries")
    print("Sample data inserted for testing purposes.")

if __name__ == "__main__":
    create_sample_database()
