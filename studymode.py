import streamlit as st
import random
from questions import questions
from config import STUDY_TIPS, EXAM_CHECKLIST, PERFORMANCE_GOALS

def show_study_tips():
    """Display study tips and best practices"""
    st.subheader("📚 Study Tips & Best Practices")
    
    for tip in STUDY_TIPS:
        st.info(tip)
    
    st.markdown("---")

def show_exam_checklist():
    """Display exam preparation checklist"""
    st.subheader("📋 Exam Preparation Checklist")
    
    for item in EXAM_CHECKLIST:
        st.write(item)
    
    st.markdown("---")

def show_performance_goals():
    """Display performance goals and targets"""
    st.subheader("🎯 Performance Goals")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Excellent", f"{PERFORMANCE_GOALS['excellent']}%+", 
                 help="90%+ accuracy - Ready for exam")
    
    with col2:
        st.metric("Good", f"{PERFORMANCE_GOALS['good']}%+", 
                 help="80-89% accuracy - Almost ready")
    
    with col3:
        st.metric("Fair", f"{PERFORMANCE_GOALS['fair']}%+", 
                 help="70-79% accuracy - Needs more practice")
    
    with col4:
        st.metric("Needs Work", f"{PERFORMANCE_GOALS['needs_improvement']}%+", 
                 help="Below 70% - Focus on weak areas")

def show_weak_areas_analysis(question_history):
    """Analyze and display weak areas based on question history"""
    if not question_history:
        return
    
    st.subheader("🔍 Weak Areas Analysis")
    
    # Count incorrect answers by question type (simplified analysis)
    incorrect_questions = [q for q in question_history if not q['is_correct']]
    
    if incorrect_questions:
        st.warning(f"You have {len(incorrect_questions)} incorrect answers to review")
        
        # Show recent incorrect questions
        st.write("**Recent Incorrect Questions:**")
        for i, q in enumerate(incorrect_questions[-3:]):  # Show last 3
            with st.expander(f"Question {i+1}: {q['question'][:50]}..."):
                st.write(f"**Your Answer:** {q['user_answer']}")
                st.write(f"**Correct Answer:** {q['correct_answer']}")
                st.write("**Question:** " + q['question'])
    else:
        st.success("🎉 No incorrect answers to review! Great job!")

def show_learning_progress(score, attempted):
    """Show learning progress and recommendations"""
    if attempted == 0:
        return
    
    accuracy = (score / attempted) * 100
    
    st.subheader("📈 Learning Progress")
    
    # Progress bar (ensure value is between 0.0 and 1.0)
    progress_value = max(0.0, min(accuracy / 100, 1.0))
    st.progress(progress_value)
    st.write(f"Current Accuracy: {accuracy:.1f}%")
    
    # Recommendations based on performance
    if accuracy >= PERFORMANCE_GOALS['excellent']:
        st.success("🌟 Excellent! You're ready for the exam!")
        st.info("Focus on maintaining your high performance and reviewing any remaining weak areas.")
    
    elif accuracy >= PERFORMANCE_GOALS['good']:
        st.warning("👍 Good progress! Almost ready for the exam.")
        st.info("Continue practicing to reach 90%+ accuracy for exam readiness.")
    
    elif accuracy >= PERFORMANCE_GOALS['fair']:
        st.warning("⚠️ Fair performance. More practice needed.")
        st.info("Focus on understanding concepts you're struggling with. Use AI explanations for deeper learning.")
    
    else:
        st.error("🚨 Needs improvement. Focus on fundamentals.")
        st.info("Start with basic concepts and gradually build up. Don't rush - understanding is key.")

def show_question_categories():
    """Show question categories and distribution"""
    st.subheader("📊 Question Categories")
    
    # AWS AI Practitioner category analysis
    categories = {
        "Machine Learning": 0,
        "SageMaker": 0,
        "Bedrock": 0,
        "AI Services": 0,
        "Data Processing": 0,
        "Model Training": 0,
        "Inference": 0,
        "Security": 0,
        "Cost Optimization": 0,
        "Best Practices": 0
    }
    
    # Count questions by keywords (AWS AI/ML focused)
    if not questions:
        st.warning("No questions available for category analysis.")
        return
    
    for question in questions:
        question_text = question['question'].lower()
        if 'sagemaker' in question_text or 'machine learning' in question_text or 'ml model' in question_text:
            categories["SageMaker"] += 1
        elif 'bedrock' in question_text or 'foundation model' in question_text or 'llm' in question_text:
            categories["Bedrock"] += 1
        elif 'rekognition' in question_text or 'comprehend' in question_text or 'transcribe' in question_text or 'polly' in question_text or 'lex' in question_text:
            categories["AI Services"] += 1
        elif 'training' in question_text or 'train' in question_text or 'epoch' in question_text or 'hyperparameter' in question_text:
            categories["Model Training"] += 1
        elif 'inference' in question_text or 'deploy' in question_text or 'endpoint' in question_text or 'prediction' in question_text:
            categories["Inference"] += 1
        elif 'data' in question_text or 'dataset' in question_text or 'preprocessing' in question_text or 'augmentation' in question_text:
            categories["Data Processing"] += 1
        elif 'security' in question_text or 'iam' in question_text or 'encryption' in question_text or 'compliance' in question_text:
            categories["Security"] += 1
        elif 'cost' in question_text or 'pricing' in question_text or 'optimization' in question_text or 'budget' in question_text:
            categories["Cost Optimization"] += 1
        elif 'bias' in question_text or 'explainability' in question_text or 'transparency' in question_text or 'governance' in question_text:
            categories["Best Practices"] += 1
        else:
            categories["Machine Learning"] += 1
    
    # Display category distribution
    col1, col2 = st.columns(2)
    
    with col1:
        for category, count in list(categories.items())[:5]:
            st.metric(category, count)
    
    with col2:
        for category, count in list(categories.items())[5:]:
            st.metric(category, count)

def show_study_recommendations(question_history):
    """Provide personalized study recommendations"""
    st.subheader("🎯 Personalized Study Recommendations")
    
    if not question_history:
        st.info("Start practicing questions to get personalized recommendations!")
        return
    
    # Analyze performance patterns
    recent_questions = question_history[-10:] if len(question_history) >= 10 else question_history
    recent_accuracy = sum(1 for q in recent_questions if q['is_correct']) / len(recent_questions) * 100
    
    st.write(f"**Recent Performance (Last {len(recent_questions)} questions):** {recent_accuracy:.1f}%")
    
    # Provide recommendations
    if recent_accuracy >= 90:
        st.success("🌟 **Recommendation:** You're doing excellent! Focus on maintaining consistency and reviewing any remaining weak areas.")
        st.write("**Next Steps:**")
        st.write("- Take full-length practice exams")
        st.write("- Review AWS AI Practitioner exam guide")
        st.write("- Practice with time constraints")
        st.write("- Explore advanced AWS AI services")
    
    elif recent_accuracy >= 80:
        st.warning("👍 **Recommendation:** Good progress! Focus on areas where you're making mistakes.")
        st.write("**Next Steps:**")
        st.write("- Review incorrect answers carefully")
        st.write("- Use AI explanations for deeper understanding")
        st.write("- Practice more questions in weak areas")
        st.write("- Focus on specific AWS AI services you're struggling with")
    
    elif recent_accuracy >= 70:
        st.warning("⚠️ **Recommendation:** More practice needed. Focus on understanding core concepts.")
        st.write("**Next Steps:**")
        st.write("- Study fundamental AWS AI/ML concepts")
        st.write("- Use AI explanations for every question")
        st.write("- Take your time to understand each answer")
        st.write("- Practice with AWS AI services hands-on")
    
    else:
        st.error("🚨 **Recommendation:** Focus on building a strong foundation.")
        st.write("**Next Steps:**")
        st.write("- Start with basic AWS AI/ML concepts")
        st.write("- Read explanations carefully")
        st.write("- Don't rush - understanding is key")
        st.write("- Consider reviewing AWS AI Practitioner training materials")
        st.write("- Practice with AWS console and labs")
