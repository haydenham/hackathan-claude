# UW Madison Study Buddy Matcher

A Streamlit web application that helps UW Madison students connect with study partners based on shared classes, interests, and availability.

## Features

- 📝 User-friendly registration form
- 🎓 Collects comprehensive student information:
  - Personal details (name, email)
  - Current and past classes
  - GPA range
  - Domain interests
  - Gender
  - Year in college
  - Weekly availability
- 💾 Stores data in JSON format
- 📊 Real-time view of registered students
- 🔄 Persistent data storage

## Installation

1. Make sure you have Python 3.7+ installed

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your environment variables:
   - Copy `.env.example` to `.env`
   - Add your Anthropic API key to the `.env` file:
   ```
   API_KEY=your_anthropic_api_key_here
   ```

## Running the Application

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## Data Storage

Student data is stored in `students_data.json` in the following format:

```json
{
  "students": [
    {
      "id": 1,
      "name": "Alex Chen",
      "email": "alex@university.edu",
      "classes_enrolled": ["CS 101", "MATH 200", "PHYS 150"],
      "past_classes": ["CS 50", "MATH 101"],
      "gpa_range": "3.5-4.0",
      "domain_interest": ["Software Engineering", "AI/ML"],
      "gender": "Male",
      "year": "Sophomore",
      "availability": ["Monday", "Wednesday", "Friday"],
      "timestamp": "2024-11-19T10:30:00Z"
    }
  ]
}
```

## Usage

1. Fill out the registration form with your information
2. Click "Submit Registration"
3. View registered students in the sidebar
4. Export or view the JSON data as needed

## Future Enhancements

- Matching algorithm to pair students
- Search and filter functionality
- Email notifications
- Student profiles
- Match recommendations
