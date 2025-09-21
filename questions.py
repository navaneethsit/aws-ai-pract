questions = [
    {
        "question": "A company makes forecasts each quarter to decide how to optimize operations to meet expected demand. The company uses ML models to make these forecasts. An AI practitioner is writing a report about the trained ML models to provide transparency and explainability to company stakeholders. What should the AI practitioner include in the report to meet the transparency and explainability requirements?",
        "options": [
            "A. Code for model training",
            "B. Partial dependence plots (PDPs)",
            "C. Sample data for training",
            "D. Model convergence tables"
        ],
        "answer": "B. Partial dependence plots (PDPs)",
        "explanation": "Partial dependence plots (PDPs) show the marginal effect of one or two features on the predicted outcome of an ML model. They are a powerful tool for explaining and visualizing how a model makes predictions, making the model more transparent to stakeholders. This directly addresses the transparency and explainability requirements."
    },
    {
        "question": "A law firm wants to build an AI application by using large language models (LLMs). The application will read legal documents and extract key points from the documents. Which solution meets these requirements?",
        "options": [
            "A. Build an automatic named entity recognition system.",
            "B. Create a recommendation engine.",
            "C. Develop a summarization chatbot.",
            "D. Develop a multi-language translation system."
        ],
        "answer": "C. Develop a summarization chatbot.",
        "explanation": "The requirement is to read legal documents and extract key points. This task is best suited for a summarization model. A summarization chatbot would be able to process the legal documents and provide a concise summary of the key points, directly meeting the stated requirements."
    },
    {
        "question": "A company wants to classify human genes into 20 categories based on gene characteristics. The company needs an ML algorithm to document how the inner mechanism of the model affects the output. Which ML algorithm meets these requirements?",
        "options": [
            "A. Decision trees",
            "B. Linear regression",
            "C. Logistic regression",
            "D. Neural networks"
        ],
        "answer": "A. Decision trees",
        "explanation": "Decision trees are known for their interpretability and explainability. The inner mechanism, which is a series of if-then rules, is easy to document and understand, making it an excellent choice for a scenario where the company needs to document how the model's inner mechanism affects the output. Other options like neural networks are often considered 'black boxes' due to their complexity, making them difficult to explain."
    },
    {
        "question": "A company has built an image classification model to predict plant diseases from photos of plant leaves. The company wants to evaluate how many images the model classified correctly. Which evaluation metric should the company use to measure the model's performance?",
        "options": [
            "A. R-squared score",
            "B. Accuracy",
            "C. Root mean squared error (RMSE)",
            "D. Learning rate"
        ],
        "answer": "B. Accuracy",
        "explanation": "Accuracy is the most straightforward metric for evaluating a classification model's performance when the goal is to determine the proportion of correct predictions. It is calculated as the number of correct predictions divided by the total number of predictions. In this case, it directly measures 'how many images the model classified correctly'."
    },
    {
        "question": "A company is using a pre-trained large language model (LLM) to build a chatbot for product recommendations. The company needs the LLM outputs to be short and written in a specific language. Which solution will align the LLM response quality with the company's expectations?",
        "options": [
            "A. Adjust the prompt.",
            "B. Choose an LLM of a different size.",
            "C. Increase the temperature.",
            "D. Increase the Top K value."
        ],
        "answer": "A. Adjust the prompt.",
        "explanation": "Adjusting the prompt is the most effective and direct way to control the output of a large language model. By specifying constraints such as 'be short' and 'write in [specific language]' in the prompt, the model can be guided to generate responses that align with the company's expectations. This is a core concept of prompt engineering."
    },
    {
        "question": "A company uses Amazon SageMaker for its ML pipeline in a production environment. The company has large input data sizes up to 1 GB and processing times up to 1 hour. The company needs near real-time latency. Which SageMaker inference option meets these requirements?",
        "options": [
            "A. Real-time inference",
            "B. Serverless inference",
            "C. Asynchronous inference",
            "D. Batch transform"
        ],
        "answer": "C. Asynchronous inference",
        "explanation": "Amazon SageMaker Asynchronous Inference is designed for large payloads and long processing times while still providing low latency. Since the company has large input data sizes (up to 1 GB) and long processing times (up to 1 hour), real-time inference might time out. Asynchronous inference is the best choice for this use case, as it allows requests to be processed in a queue, but the results are available in 'near real-time' once processing is complete."
    },
    {
        "question": "A company is using domain-specific models. The company wants to avoid creating new models from the beginning. The company instead wants to adapt pre-trained models to create models for new, related tasks. Which ML strategy meets these requirements?",
        "options": [
            "A. Increase the number of epochs.",
            "B. Use transfer learning.",
            "C. Decrease the number of epochs.",
            "D. Use unsupervised learning."
        ],
        "answer": "B. Use transfer learning.",
        "explanation": "Transfer learning is the machine learning strategy of taking a model that has been trained on a large dataset for one task and then reusing it as the starting point for a model on a new, related task. This directly matches the company's requirement to 'adapt pre-trained models to create models for new, related tasks' and avoid starting from scratch."
    },
    {
        "question": "A company is building a solution to generate images for protective eyewear. The solution must have high accuracy and must minimize the risk of incorrect annotations. Which solution will meet these requirements?",
        "options": [
            "A. Human-in-the-loop validation by using Amazon SageMaker Ground Truth Plus",
            "B. Data augmentation by using an Amazon Bedrock knowledge base",
            "C. Image recognition by using Amazon Rekognition",
            "D. Data summarization by using Amazon QuickSight Q"
        ],
        "answer": "A. Human-in-the-loop validation by using Amazon SageMaker Ground Truth Plus",
        "explanation": "For tasks requiring high accuracy and minimal incorrect annotations, human oversight is crucial. 'Human-in-the-loop' is a method that combines human intelligence with machine learning to improve the quality of a model's output. Amazon SageMaker Ground Truth Plus is a service specifically designed for high-quality data labeling and annotation, which would directly address the need for high accuracy and minimizing annotation errors."
    },
    {
        "question": "A company wants to create a chatbot by using a foundation model (FM) on Amazon Bedrock. The FM needs to access encrypted data that is stored in an Amazon S3 bucket. The data is encrypted with Amazon S3 managed keys (SSE-S3). The FM encounters a failure when attempting to access the S3 bucket data. Which solution will meet these requirements?",
        "options": [
            "A. Ensure that the role that Amazon Bedrock assumes has permission to decrypt data with the correct encryption key.",
            "B. Set the access permissions for the S3 buckets to allow public access to enable access over the internet.",
            "C. Use prompt engineering techniques to tell the model to look for information in Amazon S3.",
            "D. Ensure that the S3 data does not contain sensitive information."
        ],
        "answer": "A. Ensure that the role that Amazon Bedrock assumes has permission to decrypt data with the correct encryption key.",
        "explanation": "When using encrypted data in Amazon S3, the principal (in this case, the IAM role assumed by Amazon Bedrock) must have the necessary permissions to access and decrypt the data. The most common cause of access failures with encrypted data is a lack of permissions on the IAM role to use the decryption key. Simply setting public access (Option B) is a major security risk and won't solve the decryption issue. Prompt engineering (Option C) is for guiding model behavior, not for granting security permissions. Ensuring data is not sensitive (Option D) does not solve the access failure."
    },
    {
        "question": "A company wants to use language models to create an application for inference on edge devices. The inference must have the lowest latency possible. Which solution will meet these requirements?",
        "options": [
            "A. Deploy optimized small language models (SLMs) on edge devices.",
            "B. Deploy optimized large language models (LLMs) on edge devices.",
            "C. Incorporate a centralized small language model (SLM) API for asynchronous communication with edge devices.",
            "D. Incorporate a centralized large language model (LLM) API for asynchronous communication with edge devices."
        ],
        "answer": "A. Deploy optimized small language models (SLMs) on edge devices.",
        "explanation": "To achieve the 'lowest latency possible' on edge devices, the inference must happen locally without a network roundtrip to a centralized API. Therefore, deploying the model directly on the edge device is the correct approach. Between small and large language models, a small language model is more suitable for edge devices due to its lower computational and memory requirements, allowing for faster inference and lower latency."
    },
    {
        "question": "A company wants to build an ML model by using Amazon SageMaker. The company needs to share and manage variables for model development across multiple teams. Which SageMaker feature meets these requirements?",
        "options": [
            "A. Amazon SageMaker Feature Store",
            "B. Amazon SageMaker Data Wrangler",
            "C. Amazon SageMaker Clarify",
            "D. Amazon SageMaker Model Cards"
        ],
        "answer": "A. Amazon SageMaker Feature Store",
        "explanation": "Amazon SageMaker Feature Store is a purpose-built repository that makes it easy for data scientists and ML engineers to store, discover, and share curated features for training and inference. It addresses the need to share and manage variables (features) for model development across multiple teams."
    },
    {
        "question": "A company wants to use generative AI to increase developer productivity and software development. The company wants to use Amazon Q Developer. What can Amazon Q Developer do to help the company meet these requirements?",
        "options": [
            "A. Create software snippets, reference tracking, and open source license tracking.",
            "B. Run an application without provisioning or managing servers.",
            "C. Enable voice commands for coding and providing natural language search.",
            "D. Convert audio files to text documents by using ML models."
        ],
        "answer": "A. Create software snippets, reference tracking, and open source license tracking.",
        "explanation": "Amazon Q Developer is a generative AI-powered assistant for developers. Its primary functions include generating code snippets, providing explanations, and helping with debugging. It is also designed to help with security vulnerability scanning and ensuring open-source license compliance. This directly aligns with increasing developer productivity and software development."
    },
    {
        "question": "A financial institution is using Amazon Bedrock to develop an AI application. The application is hosted in a VPC. To meet regulatory compliance standards, the VPC is not allowed access to any internet traffic. Which AWS service or feature will meet these requirements?",
        "options": [
            "A. AWS PrivateLink",
            "B. Amazon Macie",
            "C. Amazon CloudFront",
            "D. Internet gateway"
        ],
        "answer": "A. AWS PrivateLink",
        "explanation": "AWS PrivateLink provides private connectivity between VPCs and AWS services. It allows access to Amazon Bedrock endpoints from within a VPC without using an internet gateway, VPC peering, or public IP addresses, which satisfies the regulatory compliance standard of not allowing internet traffic."
    },
    {
        "question": "A company wants to develop an educational game where users answer questions such as the following: 'A jar contains six red, four green, and three yellow marbles. What is the probability of choosing a green marble from the jar?' Which solution meets these requirements with the LEAST operational overhead?",
        "options": [
            "A. Use supervised learning to create a regression model that will predict probability.",
            "B. Use reinforcement learning to train a model to return the probability.",
            "C. Use code that will calculate probability by using simple rules and computations",
            "D. Use unsupervised learning to create a model that will estimate probability density."
        ],
        "answer": "C. Use code that will calculate probability by using simple rules and computations",
        "explanation": "The question asks for the probability of a simple event (choosing a green marble). This is a deterministic problem with a known formula (number of green marbles / total number of marbles). Using a machine learning model for such a simple, non-predictive task would be a massive over-engineering, would require significant overhead for training and deployment, and would be prone to error. A simple computation is the most efficient and accurate solution."
    },
    {
        "question": "Which metric measures the runtime efficiency of operating AI models?",
        "options": [
            "A. Customer satisfaction score (CSAT)",
            "B. Training time for each epoch",
            "C. Average response time",
            "D. Number of training instances"
        ],
        "answer": "C. Average response time",
        "explanation": "Runtime efficiency refers to the performance of a model during inference or operation. Average response time, also known as latency, is a direct measure of how quickly a model can generate an output after receiving an input. This is a key metric for evaluating the efficiency of a model in a production environment."
    },
    {
        "question": "A company is building a contact center application and wants to gain insights from customer conversations. The company wants to analyze and extract key information from the audio of the customer calls. Which solution meets these requirements?",
        "options": [
            "A. Build a conversational chatbot by using Amazon Lex.",
            "B. Transcribe call recordings by using Amazon Transcribe.",
            "C. Extract information from call recordings by using Amazon SageMaker Model Monitor.",
            "D. Create classification labels by using Amazon Comprehend."
        ],
        "answer": "B. Transcribe call recordings by using Amazon Transcribe.",
        "explanation": "To analyze and extract information from the audio of customer calls, the first step is to convert the audio into text. Amazon Transcribe is a fully managed service that uses ML to automatically convert speech to text, making the audio content accessible for further analysis."
    },
    {
        "question": "A company has petabytes of unlabeled customer data to use for an advertisement campaign. The company wants to classify its customers into tiers to advertise and promote the company's products. Which methodology should the company use to meet these requirements?",
        "options": [
            "A. Supervised learning",
            "B. Unsupervised learning",
            "C. Reinforcement learning",
            "D. Reinforcement learning from human feedback (RLHF)"
        ],
        "answer": "B. Unsupervised learning",
        "explanation": "The key challenge is the 'unlabeled customer data'. In supervised learning, the data must be labeled with the correct output. Since the data is unlabeled, a supervised approach is not feasible. Unsupervised learning algorithms, particularly clustering algorithms, are designed to find patterns and group similar data points together without needing pre-existing labels. This is a perfect fit for classifying customers into tiers based on their characteristics."
    },
    {
        "question": "An AI practitioner wants to use a foundation model (FM) to design a search application. The search application must handle queries that have text and images. Which type of FM should the AI practitioner use to power the search application?",
        "options": [
            "A. Multi-modal embedding model",
            "B. Text embedding model",
            "C. Multi-modal generation model",
            "D. Image generation model"
        ],
        "answer": "A. Multi-modal embedding model",
        "explanation": "A multi-modal embedding model can process and represent data from multiple modalities (in this case, text and images) in a single vector space. This allows a search application to perform semantic searches that can match a text query with relevant images or vice versa, which is exactly what's required for a search application that handles both text and image queries."
    },
    {
        "question": "A company uses a foundation model (FM) from Amazon Bedrock for an AI search tool. The company wants to fine-tune the model to be more accurate by using the company's data. Which strategy will successfully fine-tune the model?",
        "options": [
            "A. Provide labeled data with the prompt field and the completion field.",
            "B. Prepare the training dataset by creating a .txt file that contains multiple lines in .csv format.",
            "C. Purchase Provisioned Throughput for Amazon Bedrock.",
            "D. Train the model on journals and textbooks."
        ],
        "answer": "A. Provide labeled data with the prompt field and the completion field.",
        "explanation": "Fine-tuning a foundation model requires a structured dataset. The standard format for fine-tuning a generative AI model is to provide a collection of examples, each consisting of a 'prompt' (input) and a 'completion' (desired output). This labeled data allows the model to learn to generate specific types of responses based on the provided examples. Options B, C, and D are incorrect. B describes an incorrect file format, C is a deployment option, and D is a general training strategy that doesn't use the company's specific data."
    },
    {
        "question": "A company wants to use AI to protect its application from threats. The AI solution needs to check if an IP address is from a suspicious source. Which solution meets these requirements?",
        "options": [
            "A. Build a speech recognition system.",
            "B. Create a natural language processing (NLP) named entity recognition system.",
            "C. Develop an anomaly detection system.",
            "D. Create a fraud forecasting system."
        ],
        "answer": "C. Develop an anomaly detection system.",
        "explanation": "Checking if an IP address is 'suspicious' is a classic anomaly detection problem. An anomaly detection system can be trained on a dataset of normal, non-malicious IP addresses. When it encounters a new IP address, it can compare it to the 'normal' behavior and flag it as an anomaly if it falls outside the expected pattern, indicating a potential threat."
    },
    {
        "question": "Which feature of Amazon OpenSearch Service gives companies the ability to build vector database applications?",
        "options": [
            "A. Integration with Amazon S3 for object storage",
            "B. Support for geospatial indexing and queries",
            "C. Scalable index management and nearest neighbor search capability",
            "D. Ability to perform real-time analysis on streaming data"
        ],
        "answer": "C. Scalable index management and nearest neighbor search capability",
        "explanation": "The correct answer is C. Scalable index management and nearest neighbor search capability is a key feature of Amazon OpenSearch Service that enables companies to build vector database applications, as it supports efficient similarity searches which are essential for such use cases."
    },
    {
        "question": "A company is choosing a foundation model for a generative AI application using Amazon Bedrock. Which consideration will inform the company's decision?",
        "options": [
            "A. Temperature",
            "B. Context window",
            "C. Batch size",
            "D. Model size"
        ],
        "answer": "B. Context window",
        "explanation": "The correct answer is B. The context window determines how much information can fit into one prompt, which is critical for the company's decision when choosing a foundation model for a generative AI application using Amazon Bedrock."
    },
    {
        "question": "A company wants to use a large language model for sentiment analysis. Which prompt engineering strategy meets these requirements?",
        "options": [
            "A. Provide examples of text passages with corresponding positive or negative labels in the prompt followed by the new text passage to be classified.",
            "B. Provide a detailed explanation of sentiment analysis and how LLMs work in the prompt.",
            "C. Provide the new text passage to be classified without any additional context or examples.",
            "D. Provide the new text passage with a few examples of unrelated tasks, such as text summarization or question answering."
        ],
        "answer": "A. Provide examples of text passages with corresponding positive or negative labels in the prompt followed by the new text passage to be classified.",
        "explanation": "The correct answer is A. Providing examples of text passages with corresponding positive or negative labels in the prompt followed by the new text passage to be classified is an effective prompt engineering strategy for sentiment analysis using a large language model."
    },
    {
        "question": "Which option is a use case for generative AI models?",
        "options": [
            "A. Improving network security by using intrusion detection systems",
            "B. Creating photorealistic images from text descriptions for digital marketing",
            "C. Enhancing database performance by using optimized indexing",
            "D. Analyzing financial data to forecast stock market trends"
        ],
        "answer": "B. Creating photorealistic images from text descriptions for digital marketing",
        "explanation": "The correct answer is B. Creating photorealistic images from text descriptions for digital marketing is a well-known use case for generative AI models, leveraging their ability to generate content from textual input."
    },
    {
        "question": "Which AWS service should the company use to identify unauthorized users that are trying to access Amazon Bedrock?",
        "options": [
            "A. AWS Audit Manager",
            "B. AWS CloudTrail",
            "C. Amazon Fraud Detector",
            "D. AWS Trusted Advisor"
        ],
        "answer": "B. AWS CloudTrail",
        "explanation": "The correct answer is B. AWS CloudTrail is the appropriate service for tracking and identifying unauthorized access attempts to Amazon Bedrock, as it logs API calls and user activity, enabling the company to set appropriate IAM policies and roles."
    },
    {
        "question": "A company is concerned about prompt injection attacks and data exposure when using large language models. Which action will reduce these risks?",
        "options": [
            "A. Create a prompt template that teaches the LLM to detect attack patterns.",
            "B. Increase the temperature parameter on invocations to the LLM.",
            "C. Avoid using LLMs that are not listed in Amazon SageMaker.",
            "D. Decrease the number of input tokens on invocations of the LLM."
        ],
        "answer": "A. Create a prompt template that teaches the LLM to detect attack patterns.",
        "explanation": "The correct answer is A. Creating a prompt template that teaches the LLM to detect attack patterns helps prevent manipulation and exposure of sensitive information, reducing the risks associated with common prompt engineering techniques."
    },
    {
        "question": "A company needs to receive email notifications when ISV compliance reports become available. Which AWS service can the company use to meet this requirement?",
        "options": [
            "A. AWS Audit Manager",
            "B. AWS Artifact",
            "C. AWS Trusted Advisor",
            "D. AWS Data Exchange"
        ],
        "answer": "B. AWS Artifact",
        "explanation": "The correct answer is B. AWS Artifact is the appropriate service for receiving email notifications when ISV compliance reports become available, as it provides access to compliance documentation and notifications."
    },
    {
        "question": "A company wants to deploy a machine learning model for a web application without managing underlying infrastructure. Which solution will meet these requirements?",
        "options": [
            "A. Use Amazon SageMaker Serverless Inference to deploy the model.",
            "B. Use Amazon CloudFront to deploy the model.",
            "C. Use Amazon API Gateway to host the model and serve predictions.",
            "D. Use AWS Batch to host the model and serve predictions."
        ],
        "answer": "A. Use Amazon SageMaker Serverless Inference to deploy the model.",
        "explanation": "The correct answer is A. Amazon SageMaker Serverless Inference allows the company to deploy the model and serve predictions without managing underlying infrastructure, meeting the requirements for a web application use case."
    },
    {
        "question": "Which solution scope gives the company the MOST ownership of security responsibilities?",
        "options": [
            "A. Using a third-party enterprise application that has embedded generative AI features.",
            "B. Building an application by using an existing third-party generative AI foundation model (FM).",
            "C. Refining an existing third-party generative AI foundation model (FM) by fine-tuning the model by using data specific to the business.",
            "D. Building and training a generative AI model from scratch by using specific data that a customer owns."
        ],
        "answer": "D. Building and training a generative AI model from scratch by using specific data that a customer owns.",
        "explanation": "The correct answer is D. Building and training a generative AI model from scratch using specific customer data gives the company the most ownership of security responsibilities, as they control the entire development and deployment process."
    },
    {
        "question": "A company wants to create a conversational chatbot that adheres to the company tone. Which solution meets these requirements?",
        "options": [
            "A. Set a low limit on the number of tokens the FM can produce.",
            "B. Use batch inferencing to process detailed responses.",
            "C. Experiment and refine the prompt until the FM produces the desired responses.",
            "D. Define a higher number for the temperature parameter."
        ],
        "answer": "C. Experiment and refine the prompt until the FM produces the desired responses.",
        "explanation": "The correct answer is C. Experimenting and refining the prompt until the FM produces the desired responses ensures the chatbot adheres to the company tone, meeting the requirement for a conversational agent."
    },
    {
        "question": "An AI practitioner has a database of animal photos. The AI practitioner wants to automatically identify and categorize the animals in the photos without manual human effort. Which strategy meets these requirements?",
        "options": [
            "A. Object detection",
            "B. Anomaly detection",
            "C. Named entity recognition",
            "D. Inpainting"
        ],
        "answer": "A. Object detection",
        "explanation": "The correct answer is A. Object detection. This strategy is suitable for automatically identifying and categorizing objects, such as animals, in images without manual effort. Anomaly detection is used to identify unusual patterns, named entity recognition is for text data, and inpainting is for image restoration, none of which fit the requirement."
    },
    {
        "question": "A company wants to create an application by using Amazon Bedrock. The company has a limited budget and prefers flexibility without long-term commitment. Which Amazon Bedrock pricing model meets these requirements?",
        "options": [
            "A. On-Demand",
            "B. Model customization",
            "C. Provisioned Throughput",
            "D. Spot Instance"
        ],
        "answer": "A. On-Demand",
        "explanation": "The correct answer is A. On-Demand. This pricing model allows flexibility and no long-term commitment, fitting the company's budget and preference. Model customization, Provisioned Throughput, and Spot Instance typically involve more commitment or specific resource allocation, which do not align with the given requirements."
    },
    {
        "question": "Which AWS service or feature can help an AI development team quickly deploy and consume a foundation model (FM) within the team's VPC?",
        "options": [
            "A. Amazon Personalize",
            "B. Amazon SageMaker JumpStart",
            "C. PartyRock, an Amazon Bedrock Playground",
            "D. Amazon SageMaker endpoints"
        ],
        "answer": "B. Amazon SageMaker JumpStart",
        "explanation": "The correct answer is B. Amazon SageMaker JumpStart. This service enables quick deployment and consumption of foundation models within a VPC. Amazon Personalize is for personalization, PartyRock is a playground, and SageMaker endpoints are for inference, none of which are as directly suited for quick FM deployment as JumpStart."
    },
    {
        "question": "A company has terabytes of data in a database that the company can use for business analysis. The company wants to build an AI-based application that can build a SQL query from input text that employees provide. The employees have minimal experience with technology. Which solution meets these requirements?",
        "options": [
            "A. Generative pre-trained transformers (GPT)",
            "B. Residual neural network",
            "C. Support vector machine",
            "D. WaveNet",
        ],
        "answer": "A. Generative pre-trained transformers (GPT)",
        "explanation": "The correct answer is A. Generative pre-trained transformers (GPT). GPT models can generate SQL queries from natural language input, suitable for employees with minimal technology experience. Residual neural networks, support vector machines, and WaveNet are not designed for this text-to-SQL task."
    },
    {
        "question": "How can companies use large language models (LLMs) securely on Amazon Bedrock?",
        "options": [
            "A. Design clear and specific prompts. Configure AWS Identity and Access Management (IAM) roles and policies by using least privilege access.",
            "B. Enable AWS Audit Manager for automatic model evaluation jobs.",
            "C. Enable Amazon Bedrock automatic model evaluation jobs.",
            "D. Use Amazon CloudWatch Logs to make models explainable and to monitor for bias.",
        ],
        "answer": "A. Design clear and specific prompts. Configure AWS Identity and Access Management (IAM) roles and policies by using least privilege access.",
        "explanation": "The correct answer is A. Designing clear prompts and using IAM with least privilege access ensures secure usage of LLMs on Amazon Bedrock. The other options involve monitoring or evaluation, which are useful but not directly about securing access."
    },
    {
        "question": "A company built a deep learning model for object detection and deployed the model to production. Which AI process occurs when the model analyzes a new image to identify objects?",
        "options": [
            "A. Training",
            "B. Inference",
            "C. Model deployment",
            "D. Bias correction",
        ],
        "answer": "B. Inference",
        "explanation": "The correct answer is B. Inference. This is the process where a trained model analyzes new data, like images, to identify objects. Training is for model development, deployment is for making it available, and bias correction is a separate adjustment process."
    },
    {
        "question": "An AI practitioner is building a model to generate images of humans in various professions. The AI practitioner discovered that the input data is biased and that specific attributes affect the image generation and create bias in the model. Which technique will solve the problem?",
        "options": [
            "A. Data augmentation for imbalanced classes",
            "B. Model monitoring for class distribution",
            "C. Retrieval Augmented Generation (RAG)",
            "D. Watermark detection for images",
        ],
        "answer": "A. Data augmentation for imbalanced classes",
        "explanation": "The correct answer is A. Data augmentation for imbalanced classes. This technique can help balance the data and reduce bias in image generation. Model monitoring tracks distribution, RAG enhances generation with retrieval, and watermark detection is unrelated to bias correction."
    },
    {
        "question": "A company is implementing the Amazon Titan foundation model (FM) by using Amazon Bedrock. The company needs to supplement the model by using relevant data from the company's private data sources. Which solution will meet this requirement?",
        "options": [
            "A. Use a different FM.",
            "B. Choose a lower temperature value.",
            "C. Create an Amazon Bedrock knowledge base.",
            "D. Enable model invocation logging."
        ],
        "answer": "C. Create an Amazon Bedrock knowledge base.",
        "explanation": "The correct answer is C. Create an Amazon Bedrock knowledge base. This allows the model to incorporate private data sources. Using a different FM or adjusting temperature is not relevant, and logging does not supplement data."
    },
    {
        "question": "A company wants to deploy a conversational chatbot to answer customer questions. The chatbot is based on a fine-tuned Amazon SageMaker JumpStart model. The application must comply with multiple regulatory frameworks. Which capabilities can the company show compliance for? (Choose two.)",
        "options": [
            "A. Auto scaling inference endpoints",
            "B. Threat detection",
            "C. Data protection",
            "D. Cost optimization",
            "E. Loosely coupled microservices",
        ],
        "answer": "B. Threat detection, C. Data protection",
        "explanation": "The correct answers are B. Threat detection and C. Data protection. These capabilities directly relate to regulatory compliance for a chatbot. Auto scaling, cost optimization, and loosely coupled microservices are operational concerns, not compliance-specific."
    },
    {
        "question": "A medical company is customizing a foundation model (FM) for diagnostic purposes. The company needs the model to be transparent and explainable to meet regulatory requirements. Which solution will meet these requirements?",
        "options": [
            "A. Configure the security and compliance by using Amazon Inspector.",
            "B. Generate simple metrics, reports, and examples by using Amazon SageMaker Clarify.",
            "C. Encrypt and secure training data by using Amazon Macie.",
            "D. Gather more data. Use Amazon Rekognition to add custom labels to the data.",
        ],
        "answer": "B. Generate simple metrics, reports, and examples by using Amazon SageMaker Clarify.",
        "explanation": "The correct answer is B. Amazon SageMaker Clarify provides tools to generate metrics and reports for transparency and explainability, meeting regulatory needs. Amazon Inspector focuses on security, Macie on data protection, and Rekognition on labeling, none of which address explainability directly."
    },
    {
        "question": "A company is building a large language model (LLM) question answering chatbot. The company wants to decrease the number of actions call center employees need to take to respond to customer questions. Which business objective should the company use to evaluate the effect of the LLM chatbot?",
        "options": [
            "A. Website engagement rate",
            "B. Average call duration",
            "C. Corporate social responsibility",
            "D. Regulatory compliance",
        ],
        "answer": "B. Average call duration",
        "explanation": "The correct answer is B. Average call duration. This metric directly measures the efficiency of call center employees, which aligns with the goal of reducing the number of actions needed to respond to customer questions. A decrease in average call duration would indicate the LLM chatbot is effectively reducing employee workload."
    },
    {
        "question": "Which functionality does Amazon SageMaker Clarify provide?",
        "options": [
            "A. Integrates a Retrieval Augmented Generation (RAG) workflow",
            "B. Monitors the quality of ML models in production",
            "C. Documents critical details about ML models",
            "D. Identifies potential bias during data preparation",
        ],
        "answer": "D. Identifies potential bias during data preparation",
        "explanation": "The correct answer is D. Identifies potential bias during data preparation. Amazon SageMaker Clarify is designed to detect bias in datasets and models, helping to ensure fairness during the data preparation phase."
    },
    {
        "question": "A company is training a foundation model (FM). The company wants to increase the accuracy of the model up to a specific acceptance level. Which solution will meet these requirements?",
        "options": [
            "A. Decrease the batch size",
            "B. Increase the epochs",
            "C. Decrease the epochs",
            "D. Increase the temperature parameter",
        ],
        "answer": "B. Increase the epochs",
        "explanation": "The correct answer is B. Increase the epochs. Increasing the number of epochs allows the model to train for more iterations on the data, which can improve its accuracy up to a desired level, assuming the model is not overfitting."
    },
    {
        "question": "An ecommerce company wants to build a solution to determine customer sentiments based on written customer reviews of products. Which AWS services meet these requirements? (Choose two.)",
        "options": [
            "A. Amazon Lex",
            "B. Amazon Comprehend",
            "C. Amazon Polly",
            "D. Amazon Bedrock",
            "E. Amazon Rekognition",
        ],
        "answer": "B. Amazon Comprehend, D. Amazon Bedrock",
        "explanation": "The correct answers are B. Amazon Comprehend and D. Amazon Bedrock. Amazon Comprehend provides natural language processing to analyze sentiments in text, while Amazon Bedrock can support building and customizing models for sentiment analysis. Other options like Lex (chatbots), Polly (text-to-speech), and Rekognition (image analysis) are not suited for this specific text-based sentiment analysis task."
    },
    {
        "question": "A company is developing a new model to predict the prices of specific items. The model performed well on the training dataset. When the company deployed the model to production, the model’s performance decreased significantly. What should the company do to mitigate this problem?",
        "options": [
            "A. Reduce the volume of data that is used in training",
            "B. Add hyperparameters to the model",
            "C. Increase the volume of data that is used in training",
            "D. Increase the model training time",
        ],
        "answer": "C. Increase the volume of data that is used in training",
        "explanation": "The correct answer is C. Increase the volume of data that is used in training. The drop in performance suggests the model may be overfitting to the training data or lacks generalization. Increasing the training data can help the model better generalize to real-world scenarios."
    },
    {
        "question": "A company wants to use a pre-trained generative AI model to generate content for its marketing campaigns. The company needs to ensure that the generated content aligns with the company’s brand voice and messaging requirements. Which solution meets these requirements?",
        "options": [
            "A. Optimize the model’s architecture and hyperparameters to improve the model’s overall performance",
            "B. Increase the model’s complexity by adding more layers to the model’s architecture",
            "C. Create effective prompts that provide clear instructions and context to guide the model’s generation",
            "D. Select a large, diverse dataset to pre-train a new generative model",
        ],
        "answer": "C. Create effective prompts that provide clear instructions and context to guide the model’s generation",
        "explanation": "The correct answer is C. Create effective prompts that provide clear instructions and context to guide the model’s generation. Using well-crafted prompts can steer a pre-trained model to align with specific brand voice and messaging requirements without needing to retrain or modify the model’s architecture."
    },
    {
        "question": "A company wants to use large language models (LLMs) with Amazon Bedrock to develop a chat interface for the company’s product manuals. The manuals are stored as PDF files. Which solution meets these requirements MOST cost-effectively?",
        "options": [
            "A. Use prompt engineering to add one PDF file as context to the user prompt when the prompt is submitted to Amazon Bedrock",
            "B. Use prompt engineering to add all the PDF files as context to the user prompt when the prompt is submitted to Amazon Bedrock",
            "C. Use all the PDF documents to fine-tune a model with Amazon Bedrock. Use the fine-tuned model to process user prompts",
            "D. Upload PDF documents to an Amazon Bedrock knowledge base. Use the knowledge base to provide context when users submit prompts to Amazon Bedrock",
        ],
        "answer": "D. Upload PDF documents to an Amazon Bedrock knowledge base. Use the knowledge base to provide context when users submit prompts to Amazon Bedrock",
        "explanation": "The correct answer is D. Upload PDF documents to an Amazon Bedrock knowledge base. Using a knowledge base is the most cost-effective solution as it avoids the need for fine-tuning or manually adding context to each prompt, leveraging Bedrock’s built-in capabilities to handle large document sets efficiently."
    },
    {
        "question": "A social media company wants to use a large language model (LLM) for content moderation. The company wants to evaluate the LLM outputs for bias and potential discrimination against specific groups or individuals. Which data source should the company use to evaluate the LLM outputs with the LEAST administrative effort?",
        "options": [
            "A. User-generated content",
            "B. Moderation logs",
            "C. Content moderation guidelines",
            "D. Benchmark datasets",
        ],
        "answer": "D. Benchmark datasets",
        "explanation": "The correct answer is D. Benchmark datasets. Benchmark datasets are pre-prepared and designed to evaluate bias with minimal administrative effort, as they are standardized and readily available for testing LLM outputs, unlike user-generated content or logs which require significant processing."
    },
    {
        "question": "A loan company is building a generative AI-based solution to offer new applicants discounts based on specific business criteria. The company wants to build and use an AI model responsibly to minimize bias that could negatively affect some customers. Which actions should the company take to meet these requirements? (Choose two.)",
        "options": [
            "A. Detect imbalances or disparities in the data",
            "B. Ensure that the model runs frequently",
            "C. Evaluate the model’s behavior so that the company can provide transparency to stakeholders",
            "D. Use the Recall-Oriented Understudy for Gisting Evaluation (ROUGE) technique to ensure that the model is 100% accurate",
            "E. Ensure that the model’s inference time is within the accepted limits",
        ],
        "answer": "A. Detect imbalances or disparities in the data, C. Evaluate the model’s behavior so that the company can provide transparency to stakeholders",
        "explanation": "The correct answers are A. Detect imbalances or disparities in the data and C. Evaluate the model’s behavior so that the company can provide transparency to stakeholders. Detecting data imbalances helps identify potential bias sources, while evaluating behavior ensures transparency and accountability, both critical for responsible AI use. ROUGE is for text summarization accuracy, not bias, and other options are less relevant to bias mitigation."
    },
    {
        "question": "A company is using an Amazon Bedrock base model to summarize documents for an internal use case. The company trained a custom model to improve the summarization quality. Which action must the company take to use the custom model through Amazon Bedrock?",
        "options": [
            "A. Purchase Provisioned Throughput for the custom model",
            "B. Deploy the custom model in an Amazon SageMaker endpoint for real-time inference",
            "C. Register the model with the Amazon SageMaker Model Registry",
            "D. Grant access to the custom model in Amazon Bedrock",
        ],
        "answer": "A. Purchase Provisioned Throughput for the custom model",
        "explanation": "The correct answer is A. Purchase Provisioned Throughput for the custom model. Amazon Bedrock requires Provisioned Throughput to utilize custom models, ensuring the necessary resources are allocated for their use."
}
]