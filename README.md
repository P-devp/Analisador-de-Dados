# 📊 Python Data Analyzer - Professional Edition

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)
[![Pandas](https://img.shields.io/badge/Pandas-1.3+-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![NumPy](https://img.shields.io/badge/NumPy-1.21+-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.4+-11557C?style=for-the-badge&logo=python&logoColor=white)](https://matplotlib.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)]()

<br/>

### 🔍 *Transform Raw Data into Actionable Insights*

[📖 Features](#-features) • [🚀 Quick Start](#-quick-start) • [📊 Examples](#-examples) • [🤝 Contributing](#-contributing)

[🇧🇷 Versão em Português](README-pt-BR.md)

</div>

---

## 🌟 Overview

**Python Data Analyzer** is a comprehensive data analysis tool that automates the entire workflow from data cleaning to insight generation. Built with modern Python libraries, it provides professional-grade analytics with an intuitive interactive interface.

### ✨ Why This Tool?

- 🎯 **One-stop solution**: Load → Clean → Analyze → Visualize → Export
- 🧠 **Smart automation**: Automatic outlier detection and correlation analysis
- 📊 **Professional outputs**: Publication-ready visualizations and reports
- 🚀 **Beginner-friendly**: Interactive menu, no coding required
- 💼 **Production-ready**: Robust error handling and multiple format support

---

## ✨ Features

### 🔧 Data Processing
| Feature | Description |
|---------|-------------|
| 📁 **Multi-format Loader** | CSV, Excel, JSON, TXT support |
| 🧹 **Auto Cleaning** | Duplicate removal, null handling, type correction |
| 🎲 **Sample Dataset** | 100 sales records for quick testing |

### 📊 Analysis Capabilities
- 📈 **Numerical Analysis**: Mean, median, std, quartiles, sum
- 📋 **Categorical Analysis**: Distributions, frequencies, percentages
- 🚀 **Advanced Analytics**: 
  - Correlation matrix with classification
  - Outlier detection (IQR method)
  - Temporal trend analysis
  - Automated insights
- 💡 **Auto Insights**: Automatic pattern detection and recommendations

### 📉 Visualization
- 📊 Distribution histograms
- 📦 Box plots for outlier detection
- 🔥 Correlation heatmaps
- 📊 Bar charts for categorical data

### 💾 Export
- 📄 Detailed TXT reports
- 📊 Processed CSV files
- 🖼️ High-quality PNG graphics

---

## 🚀 Quick Start

### Prerequisites

```bash
python --version  # Requires Python 3.8+
Installation
bash
# Clone the repository
git clone https://github.com/DomenicoKrlos/python-data-analyzer.git

# Navigate to project folder
cd python-data-analyzer

# Install dependencies
pip install -r requirements.txt
Run
bash
python analisador_dados.py
Recommended Workflow
Option 2 → 🎲 Create sample data (100 records)

Option 3 → 🧹 Auto-clean and treat data

Option 4 → 📊 View basic information

Option 7 → 🚀 Run advanced analysis

Option 8 → 📈 Generate visualizations

Option 9 → 💾 Export everything

📊 Examples
Data Cleaning Output
text
🧹 DATA CLEANING AND TREATMENT
============================================================
✅ Duplicates removed: 2
🔧 Price: 5 nulls → filled with median ($350.00)
✅ Data cleaning completed successfully!
📊 Final dataset: 98 rows x 8 columns
Advanced Analysis Output
text
🚀 ADVANCED ANALYSIS
============================================================
📊 CORRELATION MATRIX:
   Quantity x Total_Sales: 0.823 (Strong - Positive)
   Price x Avg_Ticket: 0.756 (Strong - Positive)

⚠️ OUTLIER DETECTION:
   • Total_Sales: 3 outliers (3.0%)
     Bounds: [$1,200 - $45,500]

📈 TEMPORAL ANALYSIS:
   📈 Average monthly growth: 12.5%
   📈 Best month: March/2024 - $156,789
   📉 Worst month: January/2024 - $89,456

💡 AUTOMATED INSIGHTS:
   • Strong correlations found between variables
   • Outliers detected - verify special cases
📁 Project Structure
text
python-data-analyzer/
│
├── analisador_dados.py      # Main script (Professional Edition)
├── dados_vendas.csv         # Sample dataset (50 records)
├── requirements.txt         # Project dependencies
├── README.md               # Documentation (English)
├── README-pt-BR.md         # Documentation (Portuguese)
├── LICENSE                 # MIT License
│
├── graficos/               # Generated visualizations
│   ├── histogramas.png     # Variable distributions
│   ├── boxplot.png         # Outlier analysis
│   ├── correlacao.png      # Correlation matrix
│   └── categoricos.png     # Top 10 categories
│
└── relatorios/             # Exported reports
    ├── analise_[date].csv  # Processed data
    └── relatorio_[date].txt # Detailed report
🛠️ Tech Stack
Technology	Version	Purpose
Python	3.8+	Core Language
Pandas	1.3+	Data Manipulation
NumPy	1.21+	Numerical Computing
Matplotlib	3.4+	Data Visualization
Seaborn	0.11+	Statistical Graphics
OpenPyXL	3.0+	Excel Support
🎯 Use Cases
📊 Sales Analysis: Revenue, products, sellers, regions

📈 Marketing Metrics: Campaigns, conversions, ROI

💰 Financial Data: Revenue, expenses, margins

📋 Surveys & Research: Responses, profiles, NPS

🏢 HR Analytics: Headcount, turnover, performance

📚 Academic Data: Grades, attendance, correlations

🏥 Healthcare: Patient data, treatments

🛒 E-commerce: Orders, customers, products

🚀 Implemented Features
Multi-format data loading (CSV, Excel, JSON, TXT)

Automated data cleaning

Null value treatment (numeric and categorical)

Duplicate removal

Data type correction

Complete statistical analysis

Outlier detection (IQR method)

Correlation matrix with classification

Temporal trend analysis

Automated insights generation

Professional visualizations (4 chart types)

Report export (TXT and CSV)

Interactive menu interface

Robust error handling

🔜 Roadmap
Streamlit web dashboard

Machine Learning predictions

SQL database connections

REST API

Automated tests with pytest

Cloud deployment (Railway/Heroku)

🤝 Contributing
Contributions are welcome! Here's how:

🍴 Fork the repository

🌿 Create a branch (git checkout -b feature/AmazingFeature)

💾 Commit changes (git commit -m 'Add AmazingFeature')

🚀 Push to branch (git push origin feature/AmazingFeature)

📫 Open a Pull Request

👨‍💻 Author
Domenico

https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white
https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white
https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white

⭐ Show Your Support
If this project helped you, give it a ⭐️!

📝 License
Distributed under the MIT License. See LICENSE for more information.

<div align="center">
Made with ❤️ and Python

🇧🇷 Read in Portuguese | 🐛 Report Bug | ✨ Request Feature

</div> ``