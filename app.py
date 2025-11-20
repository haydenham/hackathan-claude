import streamlit as st
import json
from datetime import datetime, timezone
import os
import sys

# Import the backend matching function
sys.path.append(os.path.dirname(__file__))
from backend import get_matches

# Page configuration
st.set_page_config(
    page_title="UW Madison Study Buddy Matcher",
    page_icon="🎓",
    layout="wide"
)

# File to store student data
DATA_FILE = "students_data.json"

def load_students():
    """Load existing student data from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"students": []}

def save_students(data):
    """Save student data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_next_id(data):
    """Get the next available student ID"""
    if not data["students"]:
        return 1
    return max(student["id"] for student in data["students"]) + 1

# Initialize session state
if 'submitted' not in st.session_state:
    st.session_state.submitted = False
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'matched_students' not in st.session_state:
    st.session_state.matched_students = []
if 'match_results' not in st.session_state:
    st.session_state.match_results = None

# Header
st.title("🎓 UW Madison Study Buddy Matcher")
st.markdown("### Connect with students who share your academic interests!")
st.markdown("---")

# Check if user has submitted and should see results
if st.session_state.submitted and st.session_state.current_user:
    # Show matches page
    st.header("🎉 Your Study Buddy Matches!")
    
    match_results = st.session_state.match_results
    
    # Display summary if available
    if match_results and 'summary' in match_results:
        st.info(f"📊 {match_results['summary']}")
    
    st.markdown("---")
    
    # Display current user info
    with st.expander("📋 Your Profile", expanded=False):
        user = st.session_state.current_user
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {user['name']}")
            st.write(f"**Email:** {user['email']}")
            st.write(f"**Year:** {user['year']}")
            st.write(f"**GPA Range:** {user['gpa_range']}")
        with col2:
            st.write(f"**Classes:** {', '.join(user['classes_enrolled'])}")
            st.write(f"**Interests:** {', '.join(user['domain_interest'])}")
            st.write(f"**Available:** {', '.join(user['availability'])}")
    
    st.markdown("### 🤝 Your Top Matches")
    
    if match_results and 'matches' in match_results and len(match_results['matches']) > 0:
        # Load student database to get full details
        data = load_students()
        student_dict = {s['id']: s for s in data['students']}
        
        for i, match in enumerate(match_results['matches'], 1):
            # Get full student details
            student_id = match.get('student_id')
            student = student_dict.get(student_id, {})
            
            # Determine color based on match quality
            match_quality = match.get('match_quality', 'fair')
            if match_quality == 'excellent':
                quality_color = "🟢"
                quality_emoji = "⭐"
            elif match_quality == 'good':
                quality_color = "🟡"
                quality_emoji = "✨"
            elif match_quality == 'fair':
                quality_color = "🟠"
                quality_emoji = "💫"
            else:
                quality_color = "⚪"
                quality_emoji = "💡"
            
            with st.container():
                # Header with match quality
                col_header1, col_header2 = st.columns([3, 1])
                with col_header1:
                    st.markdown(f"#### {quality_emoji} Match #{i}: {match['name']}")
                with col_header2:
                    total_score = match.get('total_score', 0)
                    st.metric("Match Score", f"{total_score}/100")
                
                # Match quality badge
                st.markdown(f"{quality_color} **{match_quality.upper()} Match**")
                
                # Recommendation
                if 'recommendation' in match:
                    st.success(f"💡 {match['recommendation']}")
                
                # Three column layout
                col1, col2, col3 = st.columns([2, 2, 2])
                
                with col1:
                    st.write("**📚 Shared Classes**")
                    shared_classes = match.get('shared_details', {}).get('current_classes', [])
                    if shared_classes:
                        for cls in shared_classes:
                            st.write(f"✅ {cls}")
                    else:
                        st.write("_No shared current classes_")
                    
                    st.write("")
                    st.write("**📖 Past Classes in Common**")
                    shared_past = match.get('shared_details', {}).get('past_classes', [])
                    if shared_past:
                        for cls in shared_past:
                            st.write(f"• {cls}")
                    else:
                        st.write("_None_")
                
                with col2:
                    st.write("**💡 Shared Interests**")
                    shared_interests = match.get('shared_details', {}).get('domain_interests', [])
                    if shared_interests:
                        for interest in shared_interests:
                            st.write(f"✅ {interest}")
                    else:
                        st.write("_No shared interests_")
                    
                    st.write("")
                    st.write("**📅 Available Together**")
                    shared_availability = match.get('shared_details', {}).get('availability', [])
                    if shared_availability:
                        for day in shared_availability:
                            st.write(f"✅ {day}")
                    else:
                        st.write("_No overlapping availability_")
                
                with col3:
                    st.write("**📊 Score Breakdown**")
                    breakdown = match.get('score_breakdown', {})
                    st.write(f"📚 Classes: {breakdown.get('current_classes', 0)} pts")
                    st.write(f"📅 Availability: {breakdown.get('availability', 0)} pts")
                    st.write(f"💡 Interests: {breakdown.get('domain_interest', 0)} pts")
                    st.write(f"🎓 Year: {breakdown.get('year', 0)} pts")
                    st.write(f"📖 Past Classes: {breakdown.get('past_classes', 0)} pts")
                    st.write(f"📊 GPA: {breakdown.get('gpa_range', 0)} pts")
                    
                    st.write("")
                    if student:
                        st.write("**📧 Contact**")
                        st.write(f"{student.get('email', 'N/A')}")
                        if st.button(f"📩 Email {match['name'].split()[0]}", key=f"email_{student_id}"):
                            st.info(f"Opening email to {student.get('email', 'N/A')}...")
                
                st.markdown("---")
    else:
        st.warning("🔍 No matches found in the current database. You're one of the first students to register! Check back soon as more students join.")
    
    # Button to edit current profile
    st.markdown("---")
    if st.button("✏️ Edit My Profile", use_container_width=True, type="primary"):
        st.session_state.submitted = False
        st.rerun()

else:
    # Show registration form
    st.header("📝 Student Registration Form")

# Pre-populate form values if editing
current_user = st.session_state.current_user
default_name = current_user['name'] if current_user else ""
default_email = current_user['email'] if current_user else ""
default_classes_enrolled = "\n".join(current_user['classes_enrolled']) if current_user else ""
default_past_classes = "\n".join(current_user['past_classes']) if current_user else ""
default_gpa_idx = 0
if current_user and current_user['gpa_range']:
    gpa_options = ["", "3.5-4.0", "3.0-3.5", "2.5-3.0", "2.0-2.5"]
    default_gpa_idx = gpa_options.index(current_user['gpa_range']) if current_user['gpa_range'] in gpa_options else 0
default_gender_idx = 0
if current_user and current_user['gender']:
    gender_options = ["", "Male", "Female", "Non-binary", "Prefer not to say"]
    default_gender_idx = gender_options.index(current_user['gender']) if current_user['gender'] in gender_options else 0
default_year_idx = 0
if current_user and current_user['year']:
    year_options = ["", "Freshman", "Sophomore", "Junior", "Senior", "Graduate"]
    default_year_idx = year_options.index(current_user['year']) if current_user['year'] in year_options else 0

# Only show form if not on results page
if not st.session_state.submitted:
    # Create the form
    with st.form("student_form"):
        # Basic Information
        st.subheader("Basic Information")
        name = st.text_input("Full Name *", value=default_name, placeholder="e.g., Alex Chen")
        email = st.text_input("Email Address *", value=default_email, placeholder="e.g., alex@wisc.edu")
        
        # Academic Information
        st.subheader("Academic Information")
        
        # Classes Enrolled
        classes_enrolled = st.text_area(
            "Current Classes (one per line) *",
            value=default_classes_enrolled,
            placeholder="e.g.,\nCS 101\nMATH 200\nPHYS 150",
            height=100
        )
        
        # Past Classes
        past_classes = st.text_area(
            "Past Classes (one per line)",
            value=default_past_classes,
            placeholder="e.g.,\nCS 50\nMATH 101",
            height=100
        )
        
        # GPA Range
        gpa_range = st.selectbox(
            "GPA Range *",
            options=["", "3.5-4.0", "3.0-3.5", "2.5-3.0", "2.0-2.5"],
            index=default_gpa_idx
        )
        
        # Domain Interest
        st.write("Domain Interests *")
        domain_options = [
            "Software Engineering",
            "AI/ML",
            "Data Science",
            "Product Management",
            "Startups",
            "Cybersecurity",
            "Web Development",
            "Mobile Development",
            "Game Development",
            "Research",
            "Finance",
            "Consulting",
            "Other"
        ]
        
        domain_cols = st.columns(3)
        selected_domains = []
        for i, domain in enumerate(domain_options):
            with domain_cols[i % 3]:
                default_checked = current_user and domain in current_user.get('domain_interest', [])
                if st.checkbox(domain, value=default_checked, key=f"domain_{i}"):
                    selected_domains.append(domain)
        
        # Personal Information
        st.subheader("Personal Information")
        
        col_gender, col_year = st.columns(2)
        
        with col_gender:
            gender = st.selectbox(
                "Gender *",
                options=["", "Male", "Female", "Non-binary", "Prefer not to say"],
                index=default_gender_idx
            )
        
        with col_year:
            year = st.selectbox(
                "Year in College *",
                options=["", "Freshman", "Sophomore", "Junior", "Senior", "Graduate"],
                index=default_year_idx
            )
        
        # Availability
        st.subheader("Weekly Availability")
        st.write("Select days you're available to study *")
        
        days_cols = st.columns(4)
        days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        selected_days = []
        
        for i, day in enumerate(days_of_week):
            with days_cols[i % 4]:
                default_day_checked = current_user and day in current_user.get('availability', [])
                if st.checkbox(day, value=default_day_checked, key=f"day_{i}"):
                    selected_days.append(day)
        
        # Submit button
        st.markdown("---")
        submitted = st.form_submit_button("🚀 Submit Registration", use_container_width=True)
        
        if submitted:
            # Validation
            errors = []
            
            if not name.strip():
                errors.append("Name is required")
            if not email.strip():
                errors.append("Email is required")
            elif "@" not in email:
                errors.append("Please enter a valid email address")
            if not classes_enrolled.strip():
                errors.append("At least one current class is required")
            if not gpa_range:
                errors.append("GPA range is required")
            if not selected_domains:
                errors.append("At least one domain interest is required")
            if not gender:
                errors.append("Gender is required")
            if not year:
                errors.append("Year in college is required")
            if not selected_days:
                errors.append("At least one day of availability is required")
            
            if errors:
                st.error("Please fix the following errors:")
                for error in errors:
                    st.error(f"• {error}")
            else:
                # Process the data
                classes_enrolled_list = [c.strip() for c in classes_enrolled.strip().split("\n") if c.strip()]
                past_classes_list = [c.strip() for c in past_classes.strip().split("\n") if c.strip()] if past_classes.strip() else []
                
                # Load existing data
                data = load_students()
                
                # Check if we're editing or creating new
                if current_user:
                    # Update existing student
                    updated_student = {
                        "id": current_user['id'],
                        "name": name.strip(),
                        "email": email.strip(),
                        "classes_enrolled": classes_enrolled_list,
                        "past_classes": past_classes_list,
                        "gpa_range": gpa_range,
                        "domain_interest": selected_domains,
                        "gender": gender,
                        "year": year,
                        "availability": selected_days,
                        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                    }
                    
                    # Find and update the student in the data
                    for i, student in enumerate(data["students"]):
                        if student['id'] == current_user['id']:
                            data["students"][i] = updated_student
                            break
                    
                    new_student = updated_student
                else:
                    # Create new student entry
                    new_student = {
                        "id": get_next_id(data),
                        "name": name.strip(),
                        "email": email.strip(),
                        "classes_enrolled": classes_enrolled_list,
                        "past_classes": past_classes_list,
                        "gpa_range": gpa_range,
                        "domain_interest": selected_domains,
                        "gender": gender,
                        "year": year,
                        "availability": selected_days,
                        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                    }
                    
                    # Add to data
                    data["students"].append(new_student)
                
                # Save to file
                save_students(data)
                
                # Get matches from backend AI matching algorithm
                with st.spinner("🔍 Finding your perfect study buddies..."):
                    try:
                        match_results = get_matches(new_student)
                        st.session_state.match_results = match_results
                        st.session_state.current_user = new_student
                        st.session_state.submitted = True
                        
                        st.success("✅ Registration submitted successfully!")
                        st.balloons()
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error finding matches: {str(e)}")
                        st.error("Please try again or contact support if the issue persists.")

# Footer (only show on form page)
if not st.session_state.submitted:
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: gray;'>
            <p>UW Madison Study Buddy Matcher | Built with Streamlit</p>
        </div>
        """,
        unsafe_allow_html=True
    )
