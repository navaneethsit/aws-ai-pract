# Configuration file for AWS AI Practitioner Practice Exam App

# App Settings
APP_CONFIG = {
    "title": "AWS AI Practitioner Practice Exam",
    "description": "Master your AWS AI Practitioner certification skills",
    "version": "2.0",
    "author": "AWS AI Practice Team"
}

# AI Settings
AI_CONFIG = {
    "default_model": "mistralai/mixtral-8x7b-instruct",
    "max_tokens": 500,
    "temperature": 0.7,
    "timeout": 30,
    "system_prompt": "You are an AWS AI Practitioner expert and trainer. Provide clear, concise explanations that help users understand AWS AI/ML concepts deeply."
}

# Question Categories for filtering
CATEGORIES = {
    "All": "All questions",
    "Machine Learning": "Machine Learning Fundamentals",
    "SageMaker": "Amazon SageMaker Services",
    "Bedrock": "Amazon Bedrock and Foundation Models",
    "AI Services": "AWS AI Services (Rekognition, Comprehend, etc.)",
    "Data Processing": "Data Processing and Preparation",
    "Model Training": "Model Training and Optimization",
    "Inference": "Model Inference and Deployment",
    "Security": "AI Security and Compliance",
    "Cost Optimization": "Cost Optimization and Pricing",
    "Best Practices": "AI/ML Best Practices and Governance"
}

# Performance Goals
PERFORMANCE_GOALS = {
    "excellent": 90,  # 90%+ accuracy
    "good": 80,       # 80-89% accuracy
    "fair": 70,       # 70-79% accuracy
    "needs_improvement": 60  # Below 70%
}

# UI Colors and Styling
UI_CONFIG = {
    "primary_color": "#667eea",
    "secondary_color": "#764ba2",
    "success_color": "#28a745",
    "error_color": "#dc3545",
    "warning_color": "#ffc107",
    "info_color": "#2196f3"
}

# Study Tips
STUDY_TIPS = [
    "💡 Read each question carefully before selecting an answer",
    "🎯 Focus on understanding AWS AI/ML concepts, not just memorizing answers",
    "📚 Use AI explanations to deepen your knowledge of AWS services",
    "⏱️ Practice with time management to simulate exam conditions",
    "🔄 Review incorrect answers to learn from mistakes",
    "📊 Track your progress to identify weak areas",
    "🎓 Aim for 80%+ accuracy before taking the actual exam",
    "🤖 Understand the differences between AWS AI services (SageMaker, Bedrock, etc.)",
    "🔧 Practice with AWS console and hands-on labs when possible"
]

# Exam Preparation Checklist
EXAM_CHECKLIST = [
    "✅ Complete at least 50 practice questions",
    "✅ Achieve 80%+ accuracy consistently",
    "✅ Review all incorrect answers",
    "✅ Understand AWS AI/ML core concepts and services",
    "✅ Practice with time constraints",
    "✅ Take mock exams under exam conditions",
    "✅ Review AWS AI Practitioner exam guide",
    "✅ Understand SageMaker, Bedrock, and other AI services",
    "✅ Practice with AWS AI services hands-on"
]
