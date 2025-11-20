# Frontend-Backend Integration Guide

## Overview
The app.py (frontend) is now fully integrated with backend.py (AI matching algorithm).

## How It Works

### 1. User Registration Flow
1. User fills out the registration form in `app.py`
2. Form data is validated
3. User profile is saved to `students_data.json`
4. Profile is sent to `backend.py` via `get_matches()` function

### 2. Backend Processing
The `backend.py` file:
- Loads all existing students from `students_data.json`
- Sends the new student profile + all existing students to Claude AI
- Claude analyzes and scores matches based on:
  - **Current Classes** (40 points max)
  - **Availability Overlap** (25 points max)
  - **Domain Interest Similarity** (15 points max)
  - **Year in College** (10 points max)
  - **Past Classes Overlap** (10 points max)
  - **GPA Range Compatibility** (5 points bonus)
- Returns top 5 matches with detailed scoring

### 3. Results Display
The frontend displays:
- **Match Quality Badge** (Excellent/Good/Fair/Poor)
- **Match Score** (out of 100)
- **AI Recommendation** for each match
- **Shared Details**:
  - Current classes in common
  - Overlapping availability days
  - Shared domain interests
  - Past classes in common
- **Score Breakdown** for transparency
- **Contact Information** for each match

## Key Features

### Real-Time Matching
- Uses Claude AI (claude-sonnet-4) for intelligent matching
- Considers multiple criteria simultaneously
- Provides explanations for each match

### User Experience
- Loading spinner while finding matches
- Error handling with user-friendly messages
- Edit profile functionality maintains matches

### Data Flow
```
User Form → Validation → Save to JSON → Backend AI → Match Results → Display
```

## Files Modified

### app.py
- Added import for `backend.get_matches()`
- Replaced placeholder matching with real AI matching
- Enhanced results display with:
  - Match quality indicators
  - Detailed score breakdowns
  - Shared details highlighting
  - AI-generated recommendations

### backend.py
- Already configured with Claude AI
- Uses detailed scoring prompt
- Returns structured JSON with match data

### requirements.txt
- Added `anthropic` library

## Configuration

### API Key
The Anthropic API key is currently hardcoded in `backend.py`:
```python
client=Anthropic(api_key='sk-ant-api03-...')
```

**⚠️ SECURITY NOTE**: For production, move this to environment variables:
```python
import os
client=Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
```

## Testing

1. Start the app: `streamlit run app.py`
2. Fill out the registration form
3. Submit and watch the matching process
4. Review your top 5 AI-matched study buddies
5. Edit your profile to see updated matches

## Error Handling

The app handles:
- Network errors when calling Claude API
- JSON parsing errors
- Missing or invalid match data
- Empty student database scenarios

## Future Enhancements

1. **Caching**: Cache match results to reduce API calls
2. **Background Processing**: Queue matching for async processing
3. **Match History**: Track and display match history
4. **Feedback Loop**: Allow users to rate matches to improve algorithm
5. **Real-time Updates**: Notify users when new matches are found
