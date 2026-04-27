#!/usr/bin/env python3
"""
Script to deploy the rental project to GitHub
"""
import os
from git import Repo
from git.exc import InvalidGitRepositoryError

# Configuration
REPO_URL = "https://github.com/attarshaistha-tech/Shaistha_rental_project.git"
LOCAL_PATH = "."
GIT_NAME = "attarshaistha-tech"
GIT_EMAIL = "attarshaistha@gmail.com"
GITHUB_TOKEN = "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"

def setup_git_config(repo):
    """Configure git user settings for the repository"""
    with repo.config_writer() as git_config:
        git_config.set_value("user", "name", GIT_NAME)
        git_config.set_value("user", "email", GIT_EMAIL)
    print("✓ Git configuration set")

def create_gitignore():
    """Create a .gitignore file to exclude unnecessary files"""
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Jupyter Notebook
.ipynb_checkpoints/

# CSV files (optional - keep only if needed)
# *.csv

# Model files (large)
*.pkl
"""
    with open(".gitignore", "w") as f:
        f.write(gitignore_content)
    print("✓ .gitignore created")

def create_readme():
    """Create a README.md file"""
    readme_content = """# Shaistha Rental Project

## Overview
This is a Streamlit-based application that predicts rental prices based on property features including square footage, number of bathrooms, and BHK (bedrooms/hall/kitchen).

## Project Structure
- `app.py` - Main Streamlit application
- `model.pkl` - Trained machine learning model for price prediction
- `*.csv` - Dataset files for different neighborhoods/areas
- `pandas_class.ipynb` - Jupyter notebook with data analysis
- `project.ipynb` - Project notebook with experiments

## Features
- Interactive web interface for rental price prediction
- Input fields for square feet, bathrooms, and BHK
- Real-time price estimation using trained ML model

## Installation

### Requirements
- Python 3.8+
- Required packages (see setup)

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/attarshaistha-tech/Shaistha_rental_project.git
   cd Shaistha_rental_project
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

3. Install dependencies:
   ```bash
   pip install streamlit numpy scikit-learn pandas
   ```

## Running the Application

Start the Streamlit app:
```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Usage
1. Enter the square footage of the property
2. Enter the number of bathrooms
3. Enter the number of BHKs
4. Click "Predict Price" to get the estimated rental price

## Data
The project includes datasets for various neighborhoods:
- Bellandur
- Bommanahalli
- Brookefield
- Electronic City
- Kaggadasapura
- KR Puram
- Krishnarajapura
- Mahadevapura
- Varthur
- Whitefield
- Yelahanka

## Model
The rental price prediction model is built using scikit-learn and trained on historical rental data.

## Author
Created by: attarshaistha-tech

## License
This project is open source and available for educational purposes.
"""
    with open("README.md", "w") as f:
        f.write(readme_content)
    print("✓ README.md created")

def initialize_and_deploy():
    """Initialize git repository and deploy to GitHub"""
    try:
        # Check if repo already exists
        repo = Repo(LOCAL_PATH)
        print("✓ Existing git repository found")
    except InvalidGitRepositoryError:
        # Initialize new repository
        print("Initializing git repository...")
        repo = Repo.init(LOCAL_PATH)
        print("✓ Git repository initialized")
    
    # Configure git
    setup_git_config(repo)
    
    # Create .gitignore if not exists
    if not os.path.exists(".gitignore"):
        create_gitignore()
    
    # Create README if not exists
    if not os.path.exists("README.md"):
        create_readme()
    
    # Add all files
    print("Adding files to git...")
    repo.git.add(".")
    print("✓ Files added")
    
    # Commit
    try:
        repo.index.commit("Initial commit: Rental price prediction project")
        print("✓ Commit created")
    except Exception as e:
        if "nothing to commit" in str(e):
            print("✓ Nothing new to commit")
        else:
            raise
    
    # Setup remote
    repo_url_with_token = REPO_URL.replace(
        "https://",
        f"https://{GIT_NAME}:{GITHUB_TOKEN}@"
    )
    
    if "origin" in [remote.name for remote in repo.remotes]:
        print("✓ Remote 'origin' already exists")
        origin = repo.remote("origin")
        origin.set_url(repo_url_with_token)
    else:
        print("Creating remote 'origin'...")
        origin = repo.create_remote("origin", repo_url_with_token)
        print("✓ Remote 'origin' created")
    
    # Push to GitHub
    print("Pushing to GitHub...")
    origin.push("main", set_upstream=True)
    print("✓ Successfully deployed to GitHub!")
    print(f"\nYour project is now available at:")
    print(f"  {REPO_URL}")

if __name__ == "__main__":
    try:
        initialize_and_deploy()
        print("\n✅ Deployment completed successfully!")
    except Exception as e:
        print(f"\n❌ Error during deployment: {e}")
        import traceback
        traceback.print_exc()
