from database import create_table, save_chat, get_chats
from flask import Flask, render_template, request, Response
import sqlite3

app = Flask(__name__)

# ==========================
# CREATE DATABASE TABLE
# ==========================

create_table()

total_questions = 0
latest_resume = ""


total_resumes = 0
total_readiness_checks = 0



# ==========================
# CLEAR DATABASE CHATS
# ==========================

def clear_database():
    conn = sqlite3.connect("placement_bot.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM chats")

    conn.commit()
    conn.close()


# ==========================
# HOME PAGE
# ==========================

@app.route("/", methods=["GET", "POST"])
def home():

    global total_questions
    global latest_resume
    global total_resumes
    global total_readiness_checks
   
    readiness = ""
    resume = ""

    if request.method == "POST":

        # ==========================
        # CLEAR CHAT
        # ==========================

        if request.form.get("clear_chat"):

            clear_database()

        # ==========================
        # PLACEMENT CALCULATOR
        # ==========================

        elif request.form.get("aptitude"):

            try:
                aptitude = int(request.form["aptitude"])
                technical = int(request.form["technical"])
                communication = int(request.form["communication"])

                score = (aptitude + technical + communication) / 3

                if score >= 80:
                    readiness = f"Placement Readiness: {score:.1f}% - Excellent! You are Placement Ready 🚀"

                elif score >= 60:
                    readiness = f"Placement Readiness: {score:.1f}% - Good! Keep Practicing 👍"

                else:
                    readiness = f"Placement Readiness: {score:.1f}% - Needs Improvement 📚"
               
                total_readiness_checks += 1

            except:
                readiness = "Please enter valid scores."

        # ==========================
        # RESUME GENERATOR
        # ==========================

        elif request.form.get("name"):

            name = request.form["name"]
            skills = request.form["skills"]
            project = request.form["project"]

            resume = f"""
==============================
         RESUME
==============================

Name:
{name}

Skills:
{skills}

Project:
{project}

Career Objective:
To obtain a challenging position in a reputed company where I can apply my skills and grow professionally.

==============================
"""

            latest_resume = resume
            total_resumes += 1

        # ==========================
        # CHATBOT
        # ==========================

        elif request.form.get("question"):

            question = request.form["question"]
            q = question.lower()

            total_questions += 1

            if "osi" in q:

                answer = """
OSI Model Layers

1. Physical
2. Data Link
3. Network
4. Transport
5. Session
6. Presentation
7. Application
"""

            elif "dbms" in q:

                answer = """
DBMS (Database Management System)

• Stores data efficiently
• Reduces redundancy
• Provides security
• Supports backup and recovery
"""

            elif "oops" in q:

                answer = """
OOPS Concepts

• Encapsulation
• Inheritance
• Polymorphism
• Abstraction
"""

            elif "python" in q:

                answer = """
Python Applications

• AI & Machine Learning
• Web Development
• Automation
• Data Science
"""

            elif "java" in q:

                answer = """
Java Features

• Object Oriented
• Platform Independent
• Secure
• Robust
"""

            elif "c++" in q:

                answer = """
C++ Features

• Classes and Objects
• Fast Execution
• Competitive Programming
• Game Development
"""

            elif q == "c":

                answer = """
C Language

• Procedural Programming
• System Programming
• Fast and Efficient
"""

            elif "sql" in q:

                answer = """
SQL Commands

• SELECT
• INSERT
• UPDATE
• DELETE
• CREATE
"""

            elif "tcp" in q:

                answer = """
TCP Features

• Reliable
• Connection Oriented
• Error Checking
• Ordered Delivery
"""

            elif "operating system" in q or q == "os":

                answer = """
Operating System Functions

• Process Management
• Memory Management
• File Management
• Security
"""

            elif "network" in q:

                answer = """
Computer Networks

Types:
• LAN
• MAN
• WAN

Protocols:
• TCP
• IP
• HTTP
• FTP
"""

            elif "dsa" in q or "data structure" in q:

                answer = """
📚 Data Structures

• Array
• Linked List
• Stack
• Queue
• Tree
• Graph
• Hash Table
"""

            elif "machine learning" in q or "ml" in q:

                answer = """
🤖 Machine Learning

• Supervised Learning
• Unsupervised Learning
• Reinforcement Learning

Libraries:
• TensorFlow
• PyTorch
• Scikit-Learn
"""

            elif "cloud" in q:

                answer = """
☁ Cloud Computing

Platforms:
• AWS
• Azure
• Google Cloud

Services:
• Storage
• Compute
• Networking
"""

            elif "html" in q:

                answer = """
🌐 HTML

HTML stands for Hyper Text Markup Language.

Used for:
• Web Pages
• Forms
• Tables
• Multimedia
"""

            elif "css" in q:

                answer = """
🎨 CSS

CSS is used for styling web pages.

Features:
• Colors
• Layouts
• Animations
• Responsive Design
"""

            elif "javascript" in q or "js" in q:

                answer = """
⚡ JavaScript

Used for:

• Dynamic Websites
• Form Validation
• DOM Manipulation
• API Calls
"""

            elif "flask" in q:

                answer = """
🐍 Flask

Flask is a Python Web Framework.

Features:

• Routing
• Templates
• SQLite Support
• API Development
"""

            elif "github" in q:

                answer = """
🐙 GitHub

Used For:

• Code Hosting
• Version Control
• Team Collaboration
• Open Source Projects
"""
            
            elif "package" in q:

                answer = """
💰 Average Company Packages

TCS → 3.5 LPA

Infosys → 3.6 LPA

Wipro → 3.5 LPA

Cognizant → 4 LPA

Accenture → 4.5 LPA

Capgemini → 4.25 LPA

Note:
Packages vary by role and year.
"""

            elif "certification" in q:

                answer = """
📜 Recommended Certifications

• AWS Cloud Practitioner

• Google Data Analytics

• Microsoft Azure Fundamentals

• Python Certification

• Cisco Networking Basics

• Oracle SQL Certification
"""

            elif "skills" in q:

                answer = """
⭐ Top Placement Skills

• Python

• Java

• SQL

• Data Structures

• Communication Skills

• Problem Solving

• Aptitude

• Teamwork
"""

            elif "interview tips" in q:

                answer = """
🎯 Interview Tips

• Be confident

• Maintain eye contact

• Know your resume

• Explain projects clearly

• Practice HR questions

• Revise fundamentals
"""

            elif "daily challenge" in q:

                answer = """
🔥 Daily Coding Challenge

Write a program to find the second largest element in an array.

Example:

Input:
10 5 20 8

Output:
10
"""


            elif "projects" in q:

                answer = """
🚀 Final Year Projects

1. AI Placement Bot
2. Resume Analyzer
3. Face Recognition Attendance
4. Student Management System
5. Online Exam Portal
"""

            elif "company questions" in q:

                answer = """
🏢 Company Wise Questions

TCS:
• DBMS
• OOPS
• OSI

Infosys:
• SQL
• DSA

Wipro:
• Networking
• Aptitude

Accenture:
• Python
• Projects
"""

            elif "roadmap" in q:

                answer = """
🚀 Placement Roadmap

Month 1:
• Programming Basics

Month 2:
• DBMS
• OS

Month 3:
• DSA

Month 4:
• Aptitude

Month 5:
• Mock Interviews

Month 6:
• Apply for Companies
"""

            elif "coding question" in q:

                answer = """
💻 Coding Question

Find largest element in array.

Input:
10 20 5 8

Output:
20
"""

            elif "programs" in q:

                answer = """
🔥 Important Programs

1. Prime Number
2. Palindrome
3. Fibonacci
4. Factorial
5. Armstrong Number
6. Bubble Sort
7. Binary Search
"""

            elif "eligibility" in q:

                answer = """
🏢 Placement Eligibility

TCS → 60%
Infosys → 60%
Wipro → 60%
Accenture → 65%
Cognizant → 60%
Capgemini → 60%
HCL → 60%
"""

            elif "interview" in q:

                answer = """
🎤 Mock Interview

1. Tell me about yourself
2. What are your strengths?
3. Why should we hire you?
4. Explain your project
5. Where do you see yourself in 5 years?
"""

            elif "hr questions" in q:

                answer = """
🎤 HR Questions

1. Tell me about yourself

2. Why should we hire you?

3. What are your strengths?

4. What are your weaknesses?

5. Where do you see yourself in 5 years?
"""

            elif "resume" in q:

                answer = """
📄 Resume Tips

• Keep it one page
• Add projects
• Mention skills
• Include certifications
"""

            elif "quiz" in q:

                answer = """
🎯 Aptitude Quiz

What does DBMS stand for?

A. Database Management System
B. Data Backup Management System
C. Digital Base Management System

✅ Answer: A
"""

            elif "aptitude" in q:

                answer = """
🧠 Aptitude Question

A train travels 60 km in 1 hour.

What is its speed?

A. 50
B. 60
C. 70

✅ Answer: B
"""

            else:

                answer = """
🤖 AI Placement Assistant

Ask me about:

💻 Python
💻 Java
💻 C++
💻 DBMS
💻 SQL
💻 OOPS
💻 Operating System
📚 DSA
🤖 Machine Learning
☁ Cloud Computing
🌐 HTML
🎨 CSS
⚡ JavaScript
🐍 Flask
🐙 GitHub
🎤 HR Questions
🎯 Aptitude
🎤 Interview
📄 Resume
🚀 Roadmap
🏢 Company Questions
🔥 Programs
🚀 Projects
"""

            save_chat(question, answer)

    chats = get_chats()

    return render_template(
    "index.html",
    chats=chats,
    readiness=readiness,
    resume=resume,
    total_questions=total_questions,
    total_resumes=total_resumes,
    total_readiness_checks=total_readiness_checks
)


# ==========================
# DOWNLOAD RESUME
# ==========================

@app.route("/download_resume")
def download_resume():

    if latest_resume == "":
        return "Generate Resume First"

    return Response(
        latest_resume,
        mimetype="text/plain",
        headers={
            "Content-Disposition":
            "attachment; filename=Resume.txt"
        }
    )


# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":
    app.run(debug=True)