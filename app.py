import streamlit as st
import random
import requests
from questions import questions
import time
from config import APP_CONFIG, AI_CONFIG, CATEGORIES, PERFORMANCE_GOALS
from studymode import (
    show_study_tips, show_exam_checklist, show_performance_goals,
    show_weak_areas_analysis, show_learning_progress, 
    show_question_categories, show_study_recommendations
)

# ---------- Setup OpenRouter ----------
try:
    API_KEY = st.secrets["api_key"]
except KeyError:
    st.error("⚠️ API key not found in secrets. Please configure 'api_key' in your Streamlit secrets.")
    st.stop()
BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

def filter_questions_by_category(questions, category):
    """Filter questions by category based on keywords"""
    if category == "All":
        return questions
    
    filtered_questions = []
    for question in questions:
        question_text = question['question'].lower()
        options_text = ' '.join(question.get('options', [])).lower()
        full_text = f"{question_text} {options_text}"
        
        if category == "SageMaker" and ('sagemaker' in full_text or 'machine learning' in full_text or 'ml model' in full_text):
            filtered_questions.append(question)
        elif category == "Bedrock" and ('bedrock' in full_text or 'foundation model' in full_text or 'llm' in full_text):
            filtered_questions.append(question)
        elif category == "AI Services" and any(service in full_text for service in ['rekognition', 'comprehend', 'transcribe', 'polly', 'lex', 'textract']):
            filtered_questions.append(question)
        elif category == "Model Training" and any(keyword in full_text for keyword in ['training', 'train', 'epoch', 'hyperparameter', 'model training']):
            filtered_questions.append(question)
        elif category == "Inference" and any(keyword in full_text for keyword in ['inference', 'deploy', 'endpoint', 'prediction']):
            filtered_questions.append(question)
        elif category == "Data Processing" and any(keyword in full_text for keyword in ['data', 'dataset', 'preprocessing', 'augmentation']):
            filtered_questions.append(question)
        elif category == "Security" and any(keyword in full_text for keyword in ['security', 'iam', 'encryption', 'compliance']):
            filtered_questions.append(question)
        elif category == "Cost Optimization" and any(keyword in full_text for keyword in ['cost', 'pricing', 'optimization', 'budget']):
            filtered_questions.append(question)
        elif category == "Best Practices" and any(keyword in full_text for keyword in ['bias', 'explainability', 'transparency', 'governance']):
            filtered_questions.append(question)
        elif category == "Machine Learning" and ('machine learning' in full_text or 'ml' in full_text or 'algorithm' in full_text):
            filtered_questions.append(question)
    
    return filtered_questions

def start_exam_mode(questions, num_questions, category="All", time_limit_minutes=None, use_fixed_seed=False):
    """Start exam mode with specified parameters"""
    filtered_questions = filter_questions_by_category(questions, category)
    
    if len(filtered_questions) < num_questions:
        return False, f"Not enough questions in '{category}' category. Available: {len(filtered_questions)}, Requested: {num_questions}"
    
    # Use dynamic random selection (different questions each time)
    # Randomly select questions for the exam
    exam_questions = random.sample(filtered_questions, num_questions)
    
    # Store exam info for restoration (but questions will be different each time)
    st.session_state.exam_seed = None  # No fixed seed = dynamic
    
    # Reset session state for exam
    st.session_state.exam_mode = True
    st.session_state.exam_questions = exam_questions
    st.session_state.exam_current_index = 0
    st.session_state.exam_total_questions = num_questions
    st.session_state.selected_category = category
    st.session_state.current_q = exam_questions[0]
    st.session_state.exam_time_limit = time_limit_minutes * 60 if time_limit_minutes else None
    
    # Save exam questions for potential restoration
    st.session_state.saved_exam_questions = exam_questions.copy()
    
    # Reset progress for new exam
    st.session_state.score = 0
    st.session_state.question_history = []
    st.session_state.answered = False
    st.session_state.selected_answer = None
    st.session_state.selected_answers = []
    st.session_state.current_question_number = 1
    st.session_state.question_added_to_history = False
    st.session_state.score_added_for_current_question = False
    st.session_state.start_time = time.time()
    
    return True, f"Exam started with {num_questions} questions from '{category}' category"

def exit_exam_mode(clear_saved=False):
    """Exit exam mode and return to practice mode"""
    st.session_state.exam_mode = False
    st.session_state.exam_questions = []
    st.session_state.exam_current_index = 0
    st.session_state.exam_total_questions = 0
    st.session_state.exam_time_limit = None
    
    # Optionally clear saved exam questions
    if clear_saved:
        st.session_state.saved_exam_questions = []
        st.session_state.exam_seed = None
    
    # Get a new random question for practice mode
    if questions:
        st.session_state.current_q = random.choice(questions)
    st.session_state.answered = False
    st.session_state.selected_answer = None
    st.session_state.selected_answers = []
    st.session_state.current_question_number = 1
    st.session_state.question_added_to_history = False
    st.session_state.score_added_for_current_question = False

def normalize_answer(answer):
    """Normalize answer by removing trailing periods and extra whitespace"""
    if isinstance(answer, list):
        return [normalize_answer(a) for a in answer]
    return str(answer).rstrip('.').strip()

def ask_openrouter(prompt, model=None):
    if model is None:
        model = AI_CONFIG["default_model"]
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": "http://localhost",
        "X-Title": "AWS AI Practitioner Practice App",
        "Content-Type": "application/json",
    }
    data = {
        "model": model,
        "messages": [
            {"role": "system", "content": AI_CONFIG["system_prompt"]},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": AI_CONFIG["max_tokens"],
        "temperature": AI_CONFIG["temperature"]
    }
    
    try:
        response = requests.post(BASE_URL, headers=headers, json=data, timeout=AI_CONFIG["timeout"])
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
    except KeyError as e:
        raise Exception(f"Unexpected API response format: {str(e)}")
    except Exception as e:
        raise Exception(f"Unexpected error: {str(e)}")

# ---------- Page Configuration ----------
st.set_page_config(
    page_title=APP_CONFIG["title"],
    page_icon="🧑‍💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
    /* Dark theme compatibility */
    :root {
        --background-color: white;
        --text-color: black;
        --border-color: #e0e0e0;
        --card-background: #f8f9fa;
        --option-background: #f8f9fa;
        --option-border: #e9ecef;
    }
    
    /* Dark theme overrides */
    @media (prefers-color-scheme: dark) {
        :root {
            --background-color: #262730;
            --text-color: #fafafa;
            --border-color: #4a4a4a;
            --card-background: #1e1e1e;
            --option-background: #2d2d2d;
            --option-border: #4a4a4a;
        }
    }
    
    /* Streamlit dark theme detection */
    .stApp[data-testid="stAppViewContainer"] {
        --background-color: var(--st-background-color, white);
        --text-color: var(--st-text-color, black);
    }
    
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .question-card {
        background: var(--background-color, white);
        color: var(--text-color, black);
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        border: 1px solid var(--border-color, #e0e0e0);
    }
    .option-button {
        background: var(--option-background);
        border: 2px solid var(--option-border);
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        color: var(--text-color);
    }
    .option-button:hover {
        background: #e9ecef;
        border-color: #667eea;
    }
    .option-button.selected {
        background: #667eea;
        color: white;
        border-color: #667eea;
    }
    .option-button.correct {
        background: #28a745;
        color: white;
        border-color: #28a745;
    }
    .option-button.incorrect {
        background: #dc3545;
        color: white;
        border-color: #dc3545;
    }
    .stats-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
    }
    .explanation-box {
        background: var(--card-background);
        border-left: 4px solid #667eea;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
        color: var(--text-color);
    }
    .ai-explanation {
        background: var(--card-background);
        border-left: 4px solid #2196f3;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
        color: var(--text-color);
    }
    
    /* Force dark theme compatibility for Streamlit */
    .stApp {
        background-color: var(--background-color) !important;
        color: var(--text-color) !important;
    }
    
    /* Ensure question text is always visible */
    .question-card p {
        color: var(--text-color) !important;
        font-weight: 500;
    }
    
    /* Ensure option buttons are visible in dark mode */
    .stButton > button {
        background-color: var(--option-background) !important;
        color: var(--text-color) !important;
        border-color: var(--option-border) !important;
    }
</style>

<script>
// Detect Streamlit dark mode and apply appropriate styles
function detectDarkMode() {
    const isDark = document.body.classList.contains('dark') || 
                   window.matchMedia('(prefers-color-scheme: dark)').matches ||
                   document.documentElement.style.getPropertyValue('--st-background-color') === '#0e1117';
    
    if (isDark) {
        document.documentElement.style.setProperty('--background-color', '#262730');
        document.documentElement.style.setProperty('--text-color', '#fafafa');
        document.documentElement.style.setProperty('--border-color', '#4a4a4a');
        document.documentElement.style.setProperty('--card-background', '#1e1e1e');
        document.documentElement.style.setProperty('--option-background', '#2d2d2d');
        document.documentElement.style.setProperty('--option-border', '#4a4a4a');
    }
}

// Run on page load
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', detectDarkMode);
} else {
    detectDarkMode();
}

// Run when Streamlit reruns
if (window.parent && window.parent.postMessage) {
    window.parent.postMessage({type: 'streamlit:rerun'}, '*');
}
</script>
""", unsafe_allow_html=True)

# ---------- Initialize Session State ----------
if "current_q" not in st.session_state:
    if not questions:
        st.error("⚠️ No questions available. Please check the questions.py file.")
        st.stop()
    st.session_state.current_q = random.choice(questions)
if "score" not in st.session_state:
    st.session_state.score = 0
if "attempted" not in st.session_state:
    st.session_state.attempted = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None
if "selected_answers" not in st.session_state:
    st.session_state.selected_answers = []
if "show_explanation" not in st.session_state:
    st.session_state.show_explanation = False
if "question_history" not in st.session_state:
    st.session_state.question_history = []
if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()
if "exam_mode" not in st.session_state:
    st.session_state.exam_mode = False
if "exam_questions" not in st.session_state:
    st.session_state.exam_questions = []
if "exam_current_index" not in st.session_state:
    st.session_state.exam_current_index = 0
if "exam_total_questions" not in st.session_state:
    st.session_state.exam_total_questions = 0
if "selected_category" not in st.session_state:
    st.session_state.selected_category = "All"
if "exam_time_limit" not in st.session_state:
    st.session_state.exam_time_limit = None
if "current_question_number" not in st.session_state:
    st.session_state.current_question_number = 1
if "saved_exam_questions" not in st.session_state:
    st.session_state.saved_exam_questions = []
if "exam_seed" not in st.session_state:
    st.session_state.exam_seed = None
if "question_added_to_history" not in st.session_state:
    st.session_state.question_added_to_history = False
if "score_added_for_current_question" not in st.session_state:
    st.session_state.score_added_for_current_question = False
 
# Current question
if st.session_state.exam_mode and st.session_state.exam_questions:
    q = st.session_state.exam_questions[st.session_state.exam_current_index]
else:
    q = st.session_state.current_q

# ---------- Header ----------
st.markdown("""
<div class="main-header">
    <h1>🤖 AWS AI Practitioner Practice Exam</h1>
    <p>Master your AWS AI Practitioner certification skills with AI-powered explanations</p>
</div>
""", unsafe_allow_html=True)

# ---------- Navigation Tabs ----------
tab1, tab2, tab3 = st.tabs(["📝 Practice Exam", "📚 Study Mode", "📊 Analytics"])

with tab1:
    # Practice Exam Content
    st.subheader("📝 Practice Exam - Test Your Knowledge")
    
    # Question Display
    if st.session_state.exam_mode:
        question_number = st.session_state.exam_current_index + 1
        total_questions = st.session_state.exam_total_questions
        progress_text = f"Question {question_number} of {total_questions}"
        
        # Show exam timer if time limit is set
        if st.session_state.exam_time_limit:
            elapsed = time.time() - st.session_state.start_time
            remaining = max(0, st.session_state.exam_time_limit - elapsed)
            minutes, seconds = divmod(int(remaining), 60)
            timer_color = "red" if remaining < 300 else "green"  # Red if less than 5 minutes
            progress_text += f" | ⏱️ Time Remaining: <span style='color: {timer_color}'>{minutes:02d}:{seconds:02d}</span>"
    else:
        # Use the separate counter for practice mode
        question_number = st.session_state.current_question_number
        progress_text = f"Question {question_number} (Practice Mode)"
    
    st.markdown(f"""
    <div class="question-card">
        <h3>{progress_text}</h3>
        <p style="font-size: 1.1rem; line-height: 1.6;">{q['question']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Answer Options
    if not st.session_state.answered:
        st.subheader("Select your answer(s):")
        
        # Check if this is a multiple choice question
        # Use the same improved logic as in the answer validation
        answer_text = str(q.get('answer', ''))
        is_multiple_choice = isinstance(q.get('answer'), list) or (
            ',' in answer_text and 
            # Only treat as multiple choice if it contains multiple distinct option letters (A., B., C., etc.)
            len([letter for letter in ['A', 'B', 'C', 'D', 'E', 'F'] if letter + '.' in answer_text]) > 1
        )
        
        if is_multiple_choice:
            st.info("💡 This question has multiple correct answers. Select all that apply.")
            
            # Multiple choice with checkboxes
            selected_options = []
            for i, option in enumerate(q['options']):
                if st.checkbox(
                    option,
                    key=f"checkbox_{i}",
                    help="Check all correct answers"
                ):
                    selected_options.append(option)
            
            st.session_state.selected_answers = selected_options
            
            # Submit button for multiple choice
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("✅ Submit Answer", use_container_width=True, type="primary"):
                    if selected_options:
                        st.session_state.answered = True
                        st.rerun()
                    else:
                        st.warning("Please select at least one answer.")
        else:
            # Single choice with buttons
            col1, col2 = st.columns(2)
            
            for i, option in enumerate(q['options']):
                col = col1 if i < 2 else col2
                
                with col:
                    if st.button(
                        option,
                        key=f"option_{i}",
                        use_container_width=True,
                        help="Click to select this answer"
                    ):
                        st.session_state.selected_answer = option
                        st.session_state.answered = True
                        st.rerun()

    # Submit Answer (for single choice questions)
    if st.session_state.selected_answer and not st.session_state.answered:
        st.session_state.answered = True
        st.rerun()

    # Show Results
    if st.session_state.answered:
        
        # Check if answer is correct
        # Improved logic: only treat as multiple choice if answer is explicitly a list
        # or if the answer contains multiple distinct option letters (A., B., C., etc.)
        answer_text = str(q.get('answer', ''))
        is_multiple_choice = isinstance(q.get('answer'), list) or (
            ',' in answer_text and 
            # Only treat as multiple choice if it contains multiple distinct option letters (A., B., C., etc.)
            len([letter for letter in ['A', 'B', 'C', 'D', 'E', 'F'] if letter + '.' in answer_text]) > 1
        )
        
        if is_multiple_choice:
            # Handle multiple choice questions
            user_answers = st.session_state.selected_answers
            if isinstance(q['answer'], list):
                correct_answers = q['answer']
            else:
                # Split by comma and clean up, but only if it contains option letters
                correct_answers = [ans.strip() for ans in answer_text.split(',')]
            
            # Normalize answers for comparison
            normalized_user_answers = set(normalize_answer(user_answers))
            normalized_correct_answers = set(normalize_answer(correct_answers))
            
            # Check if all selected answers are correct and all correct answers are selected
            is_correct = normalized_user_answers == normalized_correct_answers
            
            if is_correct:
                if not st.session_state.score_added_for_current_question:
                    st.session_state.score += 1
                    st.session_state.score_added_for_current_question = True
                st.success("🎉 **Correct!** Well done!")
            else:
                st.error(f"❌ **Incorrect!** The correct answers are: **{', '.join(correct_answers)}**")
                st.info(f"Your answers: {', '.join(user_answers)}")
        else:
            # Handle single choice questions
            # Normalize answers for comparison
            normalized_user_answer = normalize_answer(st.session_state.selected_answer)
            normalized_correct_answer = normalize_answer(q['answer'])
            is_correct = normalized_user_answer == normalized_correct_answer
            if is_correct:
                if not st.session_state.score_added_for_current_question:
                    st.session_state.score += 1
                    st.session_state.score_added_for_current_question = True
                st.success("🎉 **Correct!** Well done!")
            else:
                st.error(f"❌ **Incorrect!** The correct answer is: **{q['answer']}**")
                st.info(f"Your answer: **{st.session_state.selected_answer}**")
        
        # Add to history only once per question
        if not st.session_state.question_added_to_history:
            user_answer = st.session_state.selected_answers if is_multiple_choice else st.session_state.selected_answer
            st.session_state.question_history.append({
                'question': q['question'],
                'user_answer': user_answer,
                'correct_answer': q['answer'],
                'is_correct': is_correct
            })
            st.session_state.question_added_to_history = True
        
        # Show explanations
        st.markdown("---")
        st.subheader("📖 Explanations")
        
        # Original explanation
        if "explanation" in q and q["explanation"]:
            st.markdown("""
            <div class="explanation-box">
                <h4>📚 Original Explanation</h4>
                <p>{explanation}</p>
            </div>
            """.format(explanation=q['explanation']), unsafe_allow_html=True)
        
        # AI explanation
        if st.button("🤖 Get AI Explanation", key="ai_explanation"):
            with st.spinner("🤔 AI is analyzing..."):
                prompt = f"""
                AWS AI Practitioner Question Analysis:
                
                Question: "{q['question']}"
                Options: {q['options']}
                Correct Answer: {q['answer']}
                
                Please provide a clear, structured explanation with the following format:
                
                **Why the correct answer is right:**
                [Explain why the correct answer is the best choice]
                
                **Why other options are wrong:**
                [Briefly explain why each incorrect option is wrong]
                
                **Key AWS AI/ML Concepts:**
                [List the main AWS AI/ML concepts and services involved]
                
                **Real-World Application:**
                [Explain how this applies in actual AWS AI/ML implementations]
                
                **AWS Service Details:**
                [Provide specific details about relevant AWS services mentioned]
                
                Keep it concise, well-formatted, and easy to read.
                """
                
                try:
                    ai_explanation = ask_openrouter(prompt)
                    
                    # Format the AI explanation for better readability
                    formatted_explanation = ai_explanation.replace("1. ", "**1.** ").replace("2. ", "**2.** ").replace("3. ", "**3.** ").replace("4. ", "**4.** ").replace("5. ", "**5.** ").replace("6. ", "**6.** ")
                    formatted_explanation = formatted_explanation.replace("Key AWS AI/ML concepts involved:", "**🔧 Key AWS AI/ML Concepts:**")
                    formatted_explanation = formatted_explanation.replace("Real-world application:", "**🌍 Real-World Application:**")
                    
                    st.markdown(f"""
                    <div class="ai-explanation">
                        <h4>🤖 AI-Powered Analysis</h4>
                        <div style="line-height: 1.6; font-size: 1rem;">
                            {formatted_explanation}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                except Exception as e:
                    st.warning(f"⚠️ AI explanation unavailable: {e}")
        
        # Next Question Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.session_state.exam_mode:
                # Exam mode - check if we're at the last question
                if st.session_state.exam_current_index < st.session_state.exam_total_questions - 1:
                    if st.button("➡️ Next Question", use_container_width=True, type="primary"):
                        st.session_state.exam_current_index += 1
                        st.session_state.answered = False
                        st.session_state.selected_answer = None
                        st.session_state.selected_answers = []
                        st.session_state.question_added_to_history = False
                        st.session_state.score_added_for_current_question = False
                        st.rerun()
                else:
                    if st.button("🏁 Finish Exam", use_container_width=True, type="primary"):
                        # Calculate final results
                        final_score = st.session_state.score
                        total_questions = st.session_state.exam_total_questions
                        accuracy = (final_score / total_questions) * 100 if total_questions > 0 else 0
                        
                        st.success(f"🎉 Exam Complete! Final Score: {final_score}/{total_questions} ({accuracy:.1f}%)")
                        
                        # Show exam results
                        st.subheader("📊 Exam Results")
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Score", f"{final_score}/{total_questions}")
                        with col2:
                            st.metric("Accuracy", f"{accuracy:.1f}%")
                        with col3:
                            elapsed_time = time.time() - st.session_state.start_time
                            st.metric("Time Taken", f"{elapsed_time/60:.1f} min")
                        
                        # Recommendation based on performance
                        if accuracy >= 80:
                            st.success("🌟 Excellent! You're ready for the actual exam!")
                        elif accuracy >= 70:
                            st.warning("👍 Good job! A bit more practice would be beneficial.")
                        else:
                            st.error("📚 Keep studying! Focus on weak areas.")
                        
                        if st.button("🔄 Take Another Exam", use_container_width=True):
                            exit_exam_mode(clear_saved=True)
                            st.rerun()
            else:
                # Practice mode
                if st.button("➡️ Next Question", use_container_width=True, type="primary"):
                    if not questions:
                        st.error("⚠️ No questions available. Please check the questions.py file.")
                        st.stop()
                    st.session_state.current_q = random.choice(questions)
                    st.session_state.answered = False
                    st.session_state.selected_answer = None
                    st.session_state.selected_answers = []
                    st.session_state.question_added_to_history = False
                    st.session_state.score_added_for_current_question = False
                    # Increment question counter for practice mode
                    st.session_state.current_question_number += 1
                    st.rerun()

with tab2:
    # Study Mode Content
    st.subheader("📚 Study Mode - Learning Resources")
    
    # Study tips and recommendations
    show_study_tips()
    show_exam_checklist()
    show_performance_goals()
    
    # Weak areas analysis
    if "question_history" in st.session_state:
        show_weak_areas_analysis(st.session_state.question_history)
        show_study_recommendations(st.session_state.question_history)
    
    # Question categories
    show_question_categories()

with tab3:
    # Analytics Content
    st.subheader("📊 Performance Analytics")
    
    questions_attempted = len(st.session_state.question_history)
    if questions_attempted > 0:
        show_learning_progress(st.session_state.score, questions_attempted)
        
        # Additional analytics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Performance Trends")
            if "question_history" in st.session_state and st.session_state.question_history:
                # Calculate recent performance
                recent_questions = st.session_state.question_history[-10:] if len(st.session_state.question_history) >= 10 else st.session_state.question_history
                recent_accuracy = sum(1 for q in recent_questions if q['is_correct']) / len(recent_questions) * 100
                st.metric("Recent Accuracy (Last 10)", f"{recent_accuracy:.1f}%")
        
        with col2:
            st.subheader("⏱️ Time Analysis")
            if questions_attempted > 0:
                avg_time = (time.time() - st.session_state.start_time) / questions_attempted
                st.metric("Average Time per Question", f"{avg_time/60:.1f} minutes")
    else:
        st.info("Start practicing to see your analytics!")

# ---------- Sidebar Stats ----------
with st.sidebar:
    # Use the correct counter based on mode
    if st.session_state.exam_mode:
        questions_attempted = st.session_state.exam_current_index
        questions_total = st.session_state.exam_total_questions
        progress_display = f"{questions_attempted}/{questions_total}"
    else:
        questions_attempted = len(st.session_state.question_history)
        progress_display = f"{st.session_state.score}/{questions_attempted}" if questions_attempted > 0 else "0/0"
    
    st.markdown("""
    <div class="stats-card">
        <h3>📊 Your Progress</h3>
        <h2>{progress}</h2>
        <p>Correct / Total Attempted</p>
    </div>
    """.format(progress=progress_display), unsafe_allow_html=True)
    
    if questions_attempted > 0:
        accuracy = (st.session_state.score / questions_attempted) * 100
        st.metric("Accuracy", f"{accuracy:.1f}%")
    
    # Timer
    if questions_attempted > 0:
        elapsed_time = time.time() - st.session_state.start_time
        st.metric("Time Elapsed", f"{elapsed_time/60:.1f} min")
    
    st.markdown("---")
    
    # Quick Actions
    st.subheader("🚀 Quick Actions")
    if st.button("🔄 Reset Progress", use_container_width=True):
        st.session_state.score = 0
        st.session_state.attempted = 0
        st.session_state.question_history = []
        st.session_state.start_time = time.time()
        st.session_state.selected_answer = None
        st.session_state.selected_answers = []
        st.session_state.answered = False
        st.session_state.current_question_number = 1
        st.session_state.question_added_to_history = False
        st.session_state.score_added_for_current_question = False
        # Get a new random question after reset
        if questions:
            st.session_state.current_q = random.choice(questions)
        st.rerun()
    
    if st.button("📚 Study Mode", use_container_width=True):
        st.session_state.show_explanation = True
        st.rerun()
    
    # Exam Mode Controls
    st.subheader("🎯 Exam Mode")
    
    if not st.session_state.exam_mode:
        # Check if there's a saved exam to restore
        if st.session_state.saved_exam_questions and len(st.session_state.saved_exam_questions) > 0:
            st.info("💾 **Saved Exam Available**")
            st.write(f"Previous exam: {len(st.session_state.saved_exam_questions)} questions from '{st.session_state.selected_category}' category")
            st.write("⚠️ Note: Questions will be different (dynamic selection)")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔄 Restore Previous Exam", use_container_width=True):
                    # Restore exam with new dynamic questions but same settings
                    success, message = start_exam_mode(
                        questions, 
                        len(st.session_state.saved_exam_questions), 
                        st.session_state.selected_category,
                        st.session_state.exam_time_limit / 60 if st.session_state.exam_time_limit else None,
                        use_fixed_seed=False  # Dynamic questions
                    )
                    if success:
                        st.success("Exam restored with new questions!")
                        st.rerun()
                    else:
                        st.error(message)
            with col2:
                if st.button("🗑️ Clear Saved Exam", use_container_width=True):
                    st.session_state.saved_exam_questions = []
                    st.session_state.exam_seed = None
                    st.rerun()
            
            st.markdown("---")
        
        # Exam setup controls
        st.write("**📝 Exam Settings:**")
        exam_category = st.selectbox("Category:", list(CATEGORIES.keys()), key="exam_category")
        num_questions = st.slider("Number of questions:", 5, len(questions), 20, key="exam_num_questions")
        time_limit = st.checkbox("Set time limit (minutes)", key="exam_time_limit_check")
        time_limit_minutes = None
        if time_limit:
            time_limit_minutes = st.slider("Time limit (minutes):", 10, 180, 60, key="exam_time_limit_minutes")
        
        st.info("🔄 **Dynamic Questions**: Each exam will have different questions randomly selected from the chosen category.")
        
        if st.button("🚀 Start Mock Exam", use_container_width=True, type="primary"):
            success, message = start_exam_mode(questions, num_questions, exam_category, time_limit_minutes)
            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)
        
        # Quick exam presets
        st.write("**Quick Exam Presets:**")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📚 All Questions", use_container_width=True):
                success, message = start_exam_mode(questions, len(questions), "All")
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        with col2:
            if st.button("📝 50 Questions", use_container_width=True):
                success, message = start_exam_mode(questions, 50, "All")
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        col3, col4 = st.columns(2)
        with col3:
            if st.button("🎯 20 Questions (All)", use_container_width=True):
                success, message = start_exam_mode(questions, 20, "All")
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        with col4:
            if st.button("🔧 10 Questions (SageMaker)", use_container_width=True):
                success, message = start_exam_mode(questions, 10, "SageMaker")
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
    else:
        # Exam in progress controls
        st.info(f"📋 **Exam in Progress**\n\nCategory: {st.session_state.selected_category}\nQuestions: {st.session_state.exam_current_index + 1}/{st.session_state.exam_total_questions}")
        
        if st.session_state.exam_time_limit:
            elapsed = time.time() - st.session_state.start_time
            remaining = max(0, st.session_state.exam_time_limit - elapsed)
            minutes, seconds = divmod(int(remaining), 60)
            st.metric("Time Remaining", f"{minutes:02d}:{seconds:02d}")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⏸️ Pause Exam", use_container_width=True):
                exit_exam_mode(clear_saved=False)  # Don't clear saved questions
                st.rerun()
        with col2:
            if st.button("❌ Exit & Clear", use_container_width=True):
                exit_exam_mode(clear_saved=True)  # Clear saved questions
                st.rerun()
    
    # Question Categories (for practice mode filtering)
    if not st.session_state.exam_mode:
        st.subheader("📋 Practice Categories")
        selected_category = st.selectbox("Filter by category:", list(CATEGORIES.keys()), key="practice_category")
        
        # Apply category filter for practice mode
        if selected_category != "All":
            filtered_questions = filter_questions_by_category(questions, selected_category)
            if filtered_questions and st.button("🎯 Practice This Category", use_container_width=True):
                st.session_state.current_q = random.choice(filtered_questions)
                st.session_state.answered = False
                st.session_state.selected_answer = None
                st.session_state.selected_answers = []
                st.session_state.current_question_number = 1
                st.session_state.question_added_to_history = False
                st.session_state.score_added_for_current_question = False
                st.rerun()
    
    # Recent Questions
    if st.session_state.question_history:
        st.subheader("🕒 Recent Questions")
        for i, q in enumerate(st.session_state.question_history[-5:]):
            st.caption(f"{i+1}. {q['question'][:50]}...")


# ---------- Footer ----------
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>💡 <strong>Tip:</strong> Use the AI explanations to deepen your understanding of AWS AI/ML concepts!</p>
    <p>🎯 <strong>Goal:</strong> Aim for 80%+ accuracy to ensure exam readiness</p>
    <p>🤖 <strong>Focus:</strong> Master SageMaker, Bedrock, and other AWS AI services</p>
</div>
""", unsafe_allow_html=True)
