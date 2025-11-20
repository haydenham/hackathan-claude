import json
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
client = Anthropic(api_key=os.getenv('API_KEY'))


main_prompt="""
You are helping match college students with study buddies. You will be given:
1. A JSON array of existing student profiles
2. A new student profile who needs matches

Your task is to score each existing student against the new student and return the top matches.

## Scoring Criteria (Total: 100 points)

### Current Classes Match (40 points max)
- Award 20 points for EACH shared class currently enrolled
- This is the most important factor for immediate study partnership

### Availability Overlap (25 points max)
- Award 8 points for EACH overlapping day of availability
- Students need to be able to meet at the same times

### Domain Interest Similarity (15 points max)
- Award 7.5 points for EACH shared domain interest
- Similar academic goals help with motivation and understanding

### Year in College (10 points max)
- Same year: 10 points
- One year apart: 5 points
- Two+ years apart: 0 points

### Past Classes Overlap (10 points max)
- Award 2 points for EACH shared past class (max 10 points)
- Shows similar academic background and preparation level

### BONUS: GPA Range Compatibility (5 points bonus)
- Same GPA range: +5 points
- This can indicate similar academic commitment levels

## Output Format

Return a JSON object with the following structure:

{
 "new_student": {
 "id": <new student id>,
 "name": "<new student name>"
 },
 "matches": [
 {
 "student_id": <matched student id>,
 "name": "<matched student name>",
 "total_score": <total points>,
 "score_breakdown": {
 "current_classes": <points>,
 "availability": <points>,
 "domain_interest": <points>,
 "year": <points>,
 "past_classes": <points>,
 "gpa_range": <points>
 },
 "shared_details": {
 "current_classes": ["<class1>", "<class2>"],
 "availability": ["<day1>", "<day2>"],
 "domain_interests": ["<interest1>", "<interest2>"],
 "past_classes": ["<class1>", "<class2>"]
 },
 "match_quality": "<excellent|good|fair|poor>",
 "recommendation": "<brief explanation of why this is a good match>"
 }
 ],
 "summary": "<brief summary of matching results>"
}

## Match Quality Thresholds
- 70+ points: "excellent" match
- 50-69 points: "good" match 
- 30-49 points: "fair" match
- Below 30: "poor" match (still include top matches even if scores are low)

## Important Instructions
1. Return ONLY the top 5 matches, ranked by total_score (highest first)
2. Be precise in calculating points - show your work in score_breakdown
3. Only include shared items in shared_details (don't list everything)
4. Provide helpful, specific recommendations for each match
5. If no good matches exist, still return the best 5 available with honest assessments
6. Your entire response must be valid JSON only - no additional text outside the JSON structure

---

## Existing Student Database (JSON):

```json
<PASTE_STUDENT_DATABASE_HERE>
```

## New Student Profile (JSON):

```json
<PASTE_NEW_STUDENT_HERE>
```

Now analyze and return the top 5 matches for the new student in the JSON format specified above.
```

---

## Example Usage

### Example New Student Input:
```json
{
 "id": 16,
 "name": "Taylor Adams",
 "email": "taylor.a@university.edu",
 "classes_enrolled": ["CS 101", "MATH 200", "ENG 100"],
 "past_classes": ["CS 50", "MATH 101"],
 "gpa_range": "3.5-4.0",
 "domain_interest": ["Software Engineering", "Web Development"],
 "gender": "Non-binary",
 "year": "Sophomore",
 "availability": ["Monday", "Wednesday", "Friday"]
}
```

### Expected Output:
```json
{
 "new_student": {
 "id": 16,
 "name": "Taylor Adams"
 },
 "matches": [
 {
 "student_id": 1,
 "name": "Alex Chen",
 "total_score": 95,
 "score_breakdown": {
 "current_classes": 40,
 "availability": 24,
 "domain_interest": 7.5,
 "year": 10,
 "past_classes": 8,
 "gpa_range": 5
 },
 "shared_details": {
 "current_classes": ["CS 101", "MATH 200"],
 "availability": ["Monday", "Wednesday", "Friday"],
 "domain_interests": ["Software Engineering"],
 "past_classes": ["CS 50", "MATH 101"]
 },
 "match_quality": "excellent",
 "recommendation": "Perfect match! You share both current classes, all availability days, same year, similar GPA, and overlapping domain interests. Alex would be an ideal study partner."
 }
 ],
 "summary": "Found 5 potential study buddies. Top match (Alex Chen) scores 95/100 with excellent compatibility across all criteria."
}
"""

def get_matches(new_student):
    with open('/Users/haydenhamilton/PERSONAL-PROJECTS/claude-hackathon/students_data.json', 'r') as f:
        student_database = json.load(f)

    # new_student = {
    # "id": 1,
    # "name": "Alex Chen",
    # "email": "alex.chen@university.edu",
    # "classes_enrolled": ["CS 101", "MATH 200", "PHYS 150"],
    # "past_classes": ["CS 50", "MATH 101", "ENG 100"],
    # "gpa_range": "3.5-4.0",
    # "domain_interest": ["Software Engineering", "AI/ML"],
    # "gender": "Male",
    # "year": "Sophomore",
    # "availability": ["Monday", "Wednesday", "Friday"],
    # "timestamp": "2024-11-19T10:30:00Z"
    # }

    # Build the prompt
    prompt = f"""
    ## The output should be in json strictly.
    {main_prompt}

    ## Existing Student Database (JSON):
    {json.dumps(student_database, indent=2)}

    ## New Student Profile (JSON):
    {json.dumps(new_student, indent=2)}

    Now analyze and return the top 5 matches for the new student in the JSON format specified above.
    """

    # Make API call
    message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=2000,
    temperature=0.3,
    messages=[
    {"role": "user", "content": prompt}
    ]
    )

    # Parse response
    response_text = message.content[0].text
    return json.loads(response_text.strip("```json"))
