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
    },
    {
        "question": "A student at a university is copying content from generative AI to write essays. Which challenge of responsible generative AI does this scenario represent?",
        "options": [
            "A. Toxicity",
            "B. Hallucinations",
            "C. Plagiarism",
            "D. Privacy"
        ],
        "answer": "C. Plagiarism",
        "explanation": "The correct answer is C. Plagiarism. Copying content from generative AI to write essays constitutes plagiarism, as it involves using someone else's generated work without proper attribution, which is a key challenge in responsible AI use. The suggested answer matches this assessment."
    },
    {
        "question": "A company needs to choose a model from Amazon Bedrock to use internally. The company must identify a model that generates responses in a style that the company's employees prefer. What should the company do to meet these requirements?",
        "options": [
            "A. Evaluate the models by using built-in prompt datasets",
            "B. Evaluate the models by using a human workforce and custom prompt datasets",
            "C. Use public model leaderboards to identify the model",
            "D. Use the model InvocationLatency runtime metrics in Amazon CloudWatch when trying models"
        ],
        "answer": "B. Evaluate the models by using a human workforce and custom prompt datasets",
        "explanation": "The correct answer is B. Evaluating models with a human workforce and custom prompt datasets allows the company to assess the style preference of employees directly, which aligns with the requirement. The suggested answer matches this assessment."
    },
    {
        "question": "A company is building an application that needs to generate synthetic data that is based on existing data. Which type of model can the company use to meet this requirement?",
        "options": [
            "A. Generative adversarial network (GAN)",
            "B. XGBoost",
            "C. Residual neural network",
            "D. WaveNet"
        ],
        "answer": "A. Generative adversarial network (GAN)",
        "explanation": "The correct answer is A. Generative adversarial network (GAN). GANs are specifically designed to generate synthetic data based on existing data, making them suitable for this requirement. The suggested answer matches this assessment."
    },
    {
        "question": "A company has installed a security camera. The company uses an ML model to evaluate the security camera footage for potential thefts. The company has discovered that the model disproportionately flags people who are members of a specific ethnic group. Which type of bias is affecting the model output?",
        "options": [
            "A. Measurement bias",
            "B. Sampling bias",
            "C. Observer bias",
            "D. Confirmation bias"
        ],
        "answer": "B. Sampling bias",
        "explanation": "The correct answer is B. Sampling bias. This occurs when the training data disproportionately represents certain groups, leading to biased model outputs, such as flagging a specific ethnic group more often. The suggested answer matches this assessment."
    },
    {
        "question": "An AI practitioner has built a deep learning model to classify the types of materials in images. The AI practitioner now wants to measure the model performance. Which metric will help the AI practitioner evaluate the performance of the model?",
        "options": [
            "A. Confusion matrix",
            "B. Correlation matrix",
            "C. R2 score",
            "D. Mean squared error (MSE)"
        ],
        "answer": "A. Confusion matrix",
        "explanation": "The correct answer is A. Confusion matrix. For a classification task like identifying material types in images, a confusion matrix is an appropriate metric to evaluate performance by showing the true vs. predicted classifications. The suggested answer matches this assessment."
    },
    {
        "question": "A company needs to build its own large language model (LLM) based on only the company's private data. The company is concerned about the environmental effect of the training process. Which Amazon EC2 instance type has the LEAST environmental effect when training LLMs?",
        "options": [
            "A. Amazon EC2 C series",
            "B. Amazon EC2 G series",
            "C. Amazon EC2 P series",
            "D. Amazon EC2 Trn series"
        ],
        "answer": "D. Amazon EC2 Trn series",
        "explanation": "The correct answer is D. Amazon EC2 Trn series. The Trn series is designed for training with optimized energy efficiency, making it the least environmentally impactful for training LLMs. The suggested answer matches this assessment."
    },
    {
        "question": "A company is building a customer service chatbot. The company wants the chatbot to improve its responses by learning from past interactions and online resources. Which AI learning strategy provides this self-improvement capability?",
        "options": [
            "A. Supervised learning with a manually curated dataset of good responses and bad responses",
            "B. Reinforcement learning with rewards for positive customer feedback",
            "C. Unsupervised learning to find clusters of similar customer inquiries",
            "D. Supervised learning with a continuously updated FAQ database"
        ],
        "answer": "B. Reinforcement learning with rewards for positive customer feedback",
        "explanation": "The correct answer is B. Reinforcement learning with rewards for positive customer feedback. This strategy allows the chatbot to learn and improve from past interactions and feedback, aligning with the requirement. The suggested answer matches this assessment."
    },
    {
        "question": "A company wants to build an interactive application for children that generates new stories based on classic stories. The company wants to use Amazon Bedrock and needs to ensure that the results and topics are appropriate for children. Which AWS service or feature will meet these requirements?",
        "options": [
            "A. Amazon Rekognition",
            "B. Amazon Bedrock playgrounds",
            "C. Guardrails for Amazon Bedrock",
            "D. Agents for Amazon Bedrock"
        ],
        "answer": "C. Guardrails for Amazon Bedrock",
        "explanation": "The correct answer is C. Guardrails for Amazon Bedrock. Guardrails ensure that generated content adheres to safety and appropriateness standards, making them suitable for a children's application. The suggested answer matches this assessment."
    },
    {
        "question": "A company has built a chatbot that can respond to natural language questions with images. The company wants to ensure that the chatbot does not return inappropriate or unwanted images. Which solution will meet these requirements?",
        "options": [
            "A. Implement moderation APIs",
            "B. Retrain the model with a general public dataset",
            "C. Perform model validation",
            "D. Automate user feedback integration"
        ],
        "answer": "A. Implement moderation APIs",
        "explanation": "The correct answer is A. Implement moderation APIs. These APIs can filter and block inappropriate images, directly addressing the requirement. The suggested answer matches this assessment."
    },
    {
        "question": "A digital devices company wants to predict customer demand for memory hardware. The company does not have coding experience or knowledge of ML algorithms and needs to develop a data-driven predictive model. The company needs to perform analysis on internal data and external data. Which solution will meet these requirements?",
        "options": [
            "A. Store the data in Amazon S3. Create ML models and demand forecast predictions by using Amazon SageMaker built-in algorithms that use the data from Amazon S3.",
            "B. Import the data into Amazon SageMaker Data Wrangler. Create ML models and demand forecast predictions by using SageMaker built-in algorithms.",
            "C. Import the data into Amazon SageMaker Data Wrangler. Build ML models and demand forecast predictions by using an Amazon Personalize Trending-Now recipe.",
            "D. Import the data into Amazon SageMaker Canvas. Build ML models and demand forecast predictions by selecting the values in the data from SageMaker Canvas."
        ],
        "answer": "D. Import the data into Amazon SageMaker Canvas. Build ML models and demand forecast predictions by selecting the values in the data from SageMaker Canvas.",
        "explanation": "The correct answer is D. Amazon SageMaker Canvas is a no-code platform that allows users without coding or ML expertise to build predictive models using internal and external data, meeting the company's requirements. The suggested answer matches this assessment."
    },
    {
        "question": "Which strategy should the AI practitioner use?",
        "options": [
            "A. Configure AWS CloudTrail as the logs destination for the model.",
            "B. Enable invocation logging in Amazon Bedrock.",
            "C. Configure AWS Audit Manager as the logs destination for the model.",
            "D. Configure model invocation logging in Amazon EventBridge."
        ],
        "answer": "B. Enable invocation logging in Amazon Bedrock.",
        "explanation": "The correct strategy is to enable invocation logging in Amazon Bedrock, as this feature is specifically designed to store invocation logs for monitoring model input and output data, which aligns with the AI practitioner's requirements."
    },
    {
        "question": "Which term describes the numerical representations of real-world objects and concepts that AI and natural language processing (NLP) models use to improve understanding of textual information?",
        "options": [
            "A. Embeddings.",
            "B. Tokens",
            "C. Models",
            "D. Binaries"
        ],
        "answer": "A. Embeddings",
        "explanation": "The correct term is 'Embeddings,' as they are numerical representations used by AI and NLP models to capture the semantic meaning of textual information, improving understanding."
    },
    {
        "question": "Which Amazon SageMaker inference option will meet these requirements?",
        "options": [
            "A. Batch transform.",
            "B. Real-time inference",
            "C. Serverless inference",
            "D. Asynchronous inference"
        ],
        "answer": "A. Batch transform",
        "explanation": "The correct option is 'Batch transform,' as it is suitable for performing inference on large datasets without the need for immediate predictions, which matches the company's requirements."
    },
    {
        "question": "Which adjustment to an inference parameter should the company make to meet these requirements?",
        "options": [
            "A. Decrease the temperature value.",
            "B. Increase the temperature value.",
            "C. Decrease the length of output tokens.",
            "D. Increase the maximum generation length."
        ],
        "answer": "A. Decrease the temperature value",
        "explanation": "Decreasing the temperature value makes the LLM produce more consistent responses by reducing randomness, which aligns with the company's need for consistent sentiment analysis outputs."
    },
    {
        "question": "Which strategy evaluates the accuracy of a foundation model (FM) that is used in image classification tasks?",
        "options": [
            "A. Calculate the total cost of resources used by the model.",
            "B. Measure the model's accuracy against a predefined benchmark dataset.",
            "C. Count the number of layers in the neural network.",
            "D. Assess the color accuracy of images processed by the model."
        ],
        "answer": "B. Measure the model's accuracy against a predefined benchmark dataset",
        "explanation": "The correct strategy is to measure the model's accuracy against a predefined benchmark dataset, as this is a standard method to evaluate the performance of a foundation model in image classification tasks."
    },
    {
        "question": "Which AWS service meets this requirement?",
        "options": [
            "A. Amazon Textract.",
            "B. Amazon Personalize",
            "C. Amazon Lex",
            "D. Amazon Transcribe"
        ],
        "answer": "A. Amazon Textract",
        "explanation": "Amazon Textract is the correct service, as it can automatically convert PDF resumes into plain text format, meeting the company's requirement for additional processing."
    },
    {
        "question": "How can the company improve the performance of the chatbot?",
        "options": [
            "A. Use few-shot prompting to define how the FM can answer the questions.",
            "B. Use domain adaptation fine-tuning to adapt the FM to complex scientific terms.",
            "C. Change the FM inference parameters.",
            "D. Clean the research paper data to remove complex scientific terms."
        ],
        "answer": "B. Use domain adaptation fine-tuning to adapt the FM to complex scientific terms",
        "explanation": "Domain adaptation fine-tuning is the correct approach to improve the chatbot's performance by adapting it to handle complex scientific terms, which is more effective than the other options after multiple prompt engineering attempts have failed."
    },
    {
        "question": "Which solution will meet these requirements?",
        "options": [
            "A. Create an Amazon Bedrock custom service role for each team that has access to only the team's customer data.",
            "B. Create a custom service role that has Amazon S3 access. Ask teams to specify the customer name on each Amazon Bedrock request.",
            "C. Redact personal data in Amazon S3. Update the S3 bucket policy to allow team access to customer data.",
            "D. Create one Amazon Bedrock role that has full Amazon S3 access. Create IAM roles for each team that have access to only each team's customer folders."
        ],
        "answer": "A. Create an Amazon Bedrock custom service role for each team that has access to only the team's customer data",
        "explanation": "The correct solution is to create a custom service role for each team with restricted access to their own customer data, aligning with the company's security policy."
    },
    {
        "question": "Which solution meets these requirements?",
        "options": [
            "A. Use Amazon Macie to scan the model's output for sensitive data and set up alerts for potential violations.",
            "B. Configure AWS CloudTrail to monitor the model's responses and create alerts for any detected personal information.",
            "C. Use Guardrails for Amazon Bedrock to filter content. Set up Amazon CloudWatch alarms for notification of policy violations.",
            "D. Implement Amazon SageMaker Model Monitor to detect data drift and receive alerts when model quality degrades."
        ],
        "answer": "C. Use Guardrails for Amazon Bedrock to filter content. Set up Amazon CloudWatch alarms for notification of policy violations",
        "explanation": "Guardrails for Amazon Bedrock can filter out personal patient information, and integrating with CloudWatch alarms meets the requirement for notifications of policy violations."
    },
    {
        "question": "Which solution meets these requirements with the LEAST implementation effort?",
        "options": [
            "A. Fine-tune the model by using additional training data that is representative of the various age ranges that the application will support.",
            "B. Add a role description to the prompt context that instructs the model of the age range that the response should target.",
            "C. Use chain-of-thought reasoning to deduce the correct style and complexity for a response suitable for that user.",
            "D. Summarize the response text depending on the age of the user so that younger users receive shorter responses."
        ],
        "answer": "B. Add a role description to the prompt context that instructs the model of the age range that the response should target",
        "explanation": "Adding a role description to the prompt context is the least effort-intensive solution, as it requires only a modification to the input rather than retraining or complex reasoning adjustments."
    },
    {
        "question": "An accounting firm wants to implement a large language model (LLM) to automate document processing. The firm must proceed responsibly to avoid potential harms. What should the firm do when developing and deploying the LLM? (Choose two.)",
        "options": [
            "A. Include fairness metrics for model evaluation.",
            "B. Adjust the temperature parameter of the model.",
            "C. Modify the training data to mitigate bias.",
            "D. Avoid overfitting on the training data.",
            "E. Apply prompt engineering techniques."
        ],
        "answer": "A. Include fairness metrics for model evaluation., C. Modify the training data to mitigate bias.",
        "explanation": "The correct answers are A and C. Including fairness metrics for model evaluation ensures the LLM is unbiased and equitable, which is crucial for responsible deployment. Modifying the training data to mitigate bias addresses potential harms by preventing skewed outputs. The other options, while potentially useful, are not specifically tied to avoiding harms in this context."
    },
    {
        "question": "A company is building an ML model. The company collected new data and analyzed the data by creating a correlation matrix, calculating statistics, and visualizing the data. Which stage of the ML pipeline is the company currently in?",
        "options": [
            "A. Data pre-processing",
            "B. Feature engineering",
            "C. Exploratory data analysis",
            "D. Hyperparameter tuning"
        ],
        "answer": "C. Exploratory data analysis",
        "explanation": "The correct answer is C. Creating a correlation matrix, calculating statistics, and visualizing data are key activities in the exploratory data analysis (EDA) stage, where the company explores and understands the dataset before further processing or modeling."
    },
    {
        "question": "An AI practitioner is using a large language model (LLM) to create content for marketing campaigns. The generated content sounds plausible and factual but is incorrect. Which problem is the LLM having?",
        "options": [
            "A. Data leakage",
            "B. Hallucination",
            "C. Overfitting",
            "D. Underfitting"
        ],
        "answer": "B. Hallucination",
        "explanation": "The correct answer is B. Hallucination occurs when an LLM generates plausible but incorrect content, which matches the description of the issue in the question."
    },
    {
        "question": "A company has documents that are missing some words because of a database error. The company wants to build an ML model that can suggest potential words to fill in the missing text. Which type of model meets this requirement?",
        "options": [
            "A. Topic modeling",
            "B. Clustering models",
            "C. Prescriptive ML models",
            "D. BERT-based models"
        ],
        "answer": "D. BERT-based models",
        "explanation": "The correct answer is D. BERT-based models are well-suited for tasks like filling in missing text (e.g., masked language modeling), which aligns with the requirement to suggest potential words."
    },
    {
        "question": "A company wants to display the total sales for its top-selling products across various retail locations in the past 12 months. Which AWS solution should the company use to automate the generation of graphs?",
        "options": [
            "A. Amazon Q in Amazon EC2",
            "B. Amazon Q Developer",
            "C. Amazon Q in Amazon QuickSight",
            "D. Amazon Q in AWS Chatbot"
        ],
        "answer": "C. Amazon Q in Amazon QuickSight",
        "explanation": "The correct answer is C. Amazon QuickSight is a business intelligence service that can automate graph generation for visualizing sales data, making it the appropriate solution."
    },
    {
        "question": "A company has built a solution by using generative AI. The solution uses large language models (LLMs) to translate training manuals from English into other languages. The company wants to evaluate the accuracy of the solution by examining the text generated for the manuals. Which model evaluation strategy meets these requirements?",
        "options": [
            "A. Bilingual Evaluation Understudy (BLEU)",
            "B. Root mean squared error (RMSE)",
            "C. Recall-Oriented Understudy for Gisting Evaluation (ROUGE)",
            "D. F1 score"
        ],
        "answer": "A. Bilingual Evaluation Understudy (BLEU)",
        "explanation": "The correct answer is A. BLEU is a metric specifically designed to evaluate the accuracy of machine-translated text by comparing it to reference translations, which fits the requirement of examining generated text for translation accuracy."
    },
    {
        "question": "A company is using few-shot prompting on a base model that is hosted on Amazon Bedrock. The model currently uses 10 examples in the prompt. The model is invoked once daily and is performing well. The company wants to lower the monthly cost. Which solution will meet these requirements?",
        "options": [
            "A. Customize the model by using fine-tuning.",
            "B. Decrease the number of tokens in the prompt.",
            "C. Increase the number of tokens in the prompt.",
            "D. Use Provisioned Throughput."
        ],
        "answer": "B. Decrease the number of tokens in the prompt.",
        "explanation": "The correct answer is B. Reducing the number of tokens in the prompt lowers the computational cost, which can decrease the monthly cost while maintaining performance with fewer examples."
    },
    {
        "question": "A company is building a chatbot to improve user experience. The company is using a large language model (LLM) from Amazon Bedrock for intent detection. The company wants to use few-shot learning to improve intent detection accuracy. Which additional data does the company need to meet these requirements?",
        "options": [
            "A. Pairs of chatbot responses and correct user intents",
            "B. Pairs of user messages and correct chatbot responses",
            "C. Pairs of user messages and correct user intents",
            "D. Pairs of user intents and correct chatbot responses"
        ],
        "answer": "C. Pairs of user messages and correct user intents",
        "explanation": "The correct answer is C. For few-shot learning in intent detection, the model needs pairs of user messages and their corresponding correct intents to learn and improve accuracy."
    },
    {
        "question": "A large retailer receives thousands of customer support inquiries about products every day. The customer support inquiries need to be processed and responded to quickly. The company wants to implement Agents for Amazon Bedrock. What are the key benefits of using Amazon Bedrock agents that could help this retailer?",
        "options": [
            "A. Generation of custom foundation models (FMs) to predict customer needs",
            "B. Automation of repetitive tasks and orchestration of complex workflows",
            "C. Automatically calling multiple foundation models (FMs) and consolidating the results",
            "D. Selecting the foundation model (FM) based on predefined criteria and metrics"
        ],
        "answer": "B. Automation of repetitive tasks and orchestration of complex workflows",
        "explanation": "The correct answer is B. Automating repetitive tasks and orchestrating complex workflows can efficiently handle the high volume of customer support inquiries, making it a key benefit for the retailer."
    },
    {
        "question": "An AI practitioner trained a custom model on Amazon Bedrock by using a training dataset that contains confidential data. The AI practitioner wants to ensure that the custom model does not generate inference responses based on confidential data. How should the AI practitioner prevent responses based on confidential data?",
        "options": [
            "A. Delete the custom model. Remove the confidential data from the training dataset. Retrain the custom model.",
            "B. Mask the confidential data in the inference responses by using dynamic data masking.",
            "C. Encrypt the confidential data in the inference responses by using Amazon SageMaker.",
            "D. Encrypt the confidential data in the custom model by using AWS Key Management Service (AWS KMS)."
        ],
        "answer": "A. Delete the custom model. Remove the confidential data from the training dataset. Retrain the custom model.",
        "explanation": "The correct answer is A. The most effective way to prevent the model from generating responses based on confidential data is to remove it from the training dataset and retrain the model, ensuring no confidential information is learned or inferred."
    },
    {
        "question": "Which option is a benefit of ongoing pre-training when fine-tuning a foundation model (FM)?",
        "options": [
            "A. Helps decrease the model's complexity",
            "B. Improves model performance over time",
            "C. Decreases the training time requirement",
            "D. Optimizes model inference time"
        ],
        "answer": "B. Improves model performance over time",
        "explanation": "Ongoing pre-training during fine-tuning allows the foundation model to continually learn and adapt, improving its performance over time by incorporating new data and refining its understanding. This is the correct answer as it aligns with the benefits of ongoing pre-training."
    },
    {
        "question": "Which factor will drive the inference costs?",
        "options": [
            "A. Number of tokens consumed",
            "B. Temperature value",
            "C. Amount of data used to train the LLM",
            "D. Total training time"
        ],
        "answer": "A. Number of tokens consumed",
        "explanation": "Inference costs for a large language model (LLM) like Amazon Bedrock are primarily driven by the number of tokens consumed during the generation process, as this directly correlates with the computational resources used. This is the correct answer based on the context of the question."
    },
    {
        "question": "What are tokens in the context of generative AI models?",
        "options": [
            "A. Tokens are the basic units of input and output that a generative AI model operates on, representing words, subwords, or other linguistic units.",
            "B. Tokens are the mathematical representations of words or concepts used in generative AI models.",
            "C. Tokens are the pre-trained weights of a generative AI model that are fine-tuned for specific tasks.",
            "D. Tokens are the specific prompts or instructions given to a generative AI model to generate output."
        ],
        "answer": "A. Tokens are the basic units of input and output that a generative AI model operates on, representing words, subwords, or other linguistic units.",
        "explanation": "Tokens are the fundamental units that a generative AI model processes, representing words, subwords, or other linguistic units. This definition aligns with standard practices in natural language processing, making it the correct answer."
    },
    {
        "question": "Which prompting attack directly exposes the configured behavior of a large language model (LLM)?",
        "options": [
            "A. Prompted persona switches",
            "B. Exploiting friendliness and trust",
            "C. Ignoring the prompt template",
            "D. Extracting the prompt template"
        ],
        "answer": "D. Extracting the prompt template",
        "explanation": "Extracting the prompt template is a prompting attack that directly exposes the configured behavior of an LLM by revealing the underlying structure or instructions used to guide its responses. This is the correct answer as it specifically targets the model's configuration."
    },
    {
        "question": "Which security technique is this an example of?",
        "options": [
            "A. Fuzzing training data to find vulnerabilities",
            "B. Denial of service (DoS)",
            "C. Penetration testing with authorization",
            "D. Jailbreak"
        ],
        "answer": "D. Jailbreak",
        "explanation": "Jailbreaking a foundation model to bypass safety features and generate harmful content is a security technique aimed at testing the model's vulnerabilities. This matches the scenario described, making it the correct answer."
    },
    {
        "question": "Which security aspect will the company be responsible for?",
        "options": [
            "A. Patching and updating the versions of Amazon Bedrock",
            "B. Protecting the infrastructure that hosts Amazon Bedrock",
            "C. Securing the company's data in transit and at rest",
            "D. Provisioning Amazon Bedrock within the company network"
        ],
        "answer": "C. Securing the company's data in transit and at rest",
        "explanation": "When using a managed service like Amazon Bedrock, the company is responsible for securing its own data in transit and at rest, as per the AWS shared responsibility model. This is the correct answer based on AWS practices."
    },
    {
        "question": "Which strategy gives the company the ability to evaluate the LLMs with the LEAST operational overhead?",
        "options": [
            "A. Crowd-sourced evaluation",
            "B. Automatic model evaluation",
            "C. Model evaluation with human workers",
            "D. Reinforcement learning from human feedback (RLHF)"
        ],
        "answer": "B. Automatic model evaluation",
        "explanation": "Automatic model evaluation requires the least operational overhead as it leverages automated processes to assess model performance, reducing the need for human intervention or extensive manual effort. This is the correct answer given the focus on minimizing overhead."
    },
    {
        "question": "Which AWS service meets these requirements?",
        "options": [
            "A. Amazon S3",
            "B. Amazon Elastic Block Store (Amazon EBS)",
            "C. Amazon Elastic File System (Amazon EFS)",
            "D. AWS Snowcone"
        ],
        "answer": "A. Amazon S3",
        "explanation": "Amazon S3 is the appropriate AWS service for uploading a dataset that Amazon Bedrock can use for validation, as it provides scalable object storage suitable for such purposes. This is the correct answer based on the context."
    },
    {
        "question": "Which solution will meet this requirement?",
        "options": [
            "A. Use Amazon Inspector to monitor SageMaker Studio",
            "B. Use Amazon Macie to monitor SageMaker Studio",
            "C. Configure SageMaker to use a VPC with an S3 endpoint",
            "D. Configure SageMaker to use S3 Glacier Deep Archive"
        ],
        "answer": "C. Configure SageMaker to use a VPC with an S3 endpoint",
        "explanation": "Configuring SageMaker to use a VPC with an S3 endpoint allows secure data flow from Amazon S3 to SageMaker Studio without requiring internet access, meeting the company's needs. This is the correct answer based on AWS best practices."
    },
    {
        "question": "Which solution will meet these requirements?",
        "options": [
            "A. Run SageMaker training and inference by using SageMaker Experiments",
            "B. Run SageMaker training and Inference by using network isolation",
            "C. Encrypt the data at rest by using encryption for SageMaker geospatial capabilities.",
            "D. Associate appropriate AWS Identity and Access Management (IAM) roles with the SageMaker jobs."
        ],
        "answer": "B. Run SageMaker training and Inference by using network isolation",
        "explanation": "Running SageMaker training and inference using network isolation ensures the jobs run in an isolated environment without internet access, complying with regulatory requirements. This is the correct answer based on the scenario."
    },
    {
        "question": "Which prompting technique can protect against prompt injection attacks?",
        "options": [
            "A. Adversarial prompting",
            "B. Zero-shot prompting",
            "C. Least-to-most prompting",
            "D. Chain-of-thought prompting"
        ],
        "answer": "A. Adversarial prompting",
        "explanation": "Adversarial prompting involves designing prompts that make the model more robust to malicious inputs, such as prompt injections, by training or prompting the model to resist or detect adversarial attempts. The other options are standard prompting techniques that do not specifically address security against injection attacks."
    },
    {
        "question": "A retail store wants to predict the demand for a specific product for the next few weeks by using the Amazon SageMaker DeepAR forecasting algorithm. Which type of data will meet this requirement?",
        "options": [
            "A. Text data",
            "B. Image data",
            "C. Time series data",
            "D. Binary data"
        ],
        "answer": "C. Time series data",
        "explanation": "Amazon SageMaker DeepAR is a supervised learning algorithm specifically designed for forecasting scalar time series data using recurrent neural networks. It requires time series data, such as historical sales over time, to predict future demand. Text, image, and binary data are not suitable for this forecasting model."
    },
    {
        "question": "A company wants to create a new solution by using AWS Glue. The company has minimal programming experience with AWS Glue. Which AWS service can help the company use AWS Glue?",
        "options": [
            "A. Amazon Q Developer",
            "B. AWS Config",
            "C. Amazon Personalize",
            "D. Amazon Comprehend"
        ],
        "answer": "A. Amazon Q Developer",
        "explanation": "Amazon Q Developer is a generative AI-powered assistant that helps developers with coding tasks, including generating code for AWS services like AWS Glue, making it easier for those with minimal programming experience. AWS Config is for resource configuration, Amazon Personalize for recommendations, and Amazon Comprehend for NLP tasks."
    },
    {
        "question": "A software company builds tools for customers. The company wants to use AI to increase software development productivity. Which solution will meet these requirements?",
        "options": [
            "A. Use a binary classification model to generate code reviews.",
            "B. Install code recommendation software in the company's developer tools.",
            "C. Install a code forecasting tool to predict potential code issues.",
            "D. Use a natural language processing (NLP) tool to generate code."
        ],
        "answer": "B. Install code recommendation software in the company's developer tools.",
        "explanation": "Code recommendation software, such as AI-powered code completion tools, directly enhances developer productivity by suggesting code snippets in real-time within IDEs. While NLP for code generation (D) is related, installing recommendation software is a broader, practical integration for productivity. Binary classification for reviews (A) and forecasting issues (C) are more niche."
    },
    {
        "question": "A company has fine-tuned a large language model (LLM) to answer questions for a help desk. The company wants to determine if the fine-tuning has enhanced the model's accuracy. Which metric should the company use for the evaluation?",
        "options": [
            "A. Precision",
            "B. Time to first token",
            "C. F1 score",
            "D. Word error rate"
        ],
        "answer": "C. F1 score",
        "explanation": "The F1 score is a harmonic mean of precision and recall, making it a suitable metric for evaluating the accuracy of a question-answering model where both false positives and false negatives matter. Precision alone (A) ignores recall, time to first token (B) measures latency, and word error rate (D) is for speech recognition."
    },
    {
        "question": "A large retail bank wants to develop an ML system to help the risk management team decide on loan allocations for different demographics. What must the bank do to develop an unbiased ML model?",
        "options": [
            "A. Reduce the size of the training dataset.",
            "B. Ensure that the ML model predictions are consistent with historical results.",
            "C. Create a different ML model for each demographic group.",
            "D. Measure class imbalance on the training dataset. Adapt the training process accordingly."
        ],
        "answer": "D. Measure class imbalance on the training dataset. Adapt the training process accordingly.",
        "explanation": "Class imbalance in training data can lead to biased models, especially in demographic-sensitive applications like loan allocation. Measuring and adapting (e.g., via oversampling or weighting) helps mitigate bias. Reducing dataset size (A) worsens issues, historical consistency (B) may perpetuate bias, and separate models per group (C) could introduce discrimination."
    },
    {
        "question": "A company is developing a mobile ML app that uses a phone's camera to diagnose and treat insect bites. The company wants to train an image classification model by using a diverse dataset of insect bite photos from different genders, ethnicities, and geographic locations around the world. Which principle of responsible AI does the company demonstrate in this scenario?",
        "options": [
            "A. Fairness",
            "B. Explainability",
            "C. Governance",
            "D. Transparency"
        ],
        "answer": "A. Fairness",
        "explanation": "Using a diverse dataset ensures the model performs equitably across different groups, demonstrating the responsible AI principle of fairness to avoid bias. Explainability (B) is about understanding decisions, governance (C) about oversight, and transparency (D) about openness in processes."
    },
    {
        "question": "A company wants to implement a large language model (LLM) based chatbot to provide customer service agents with real-time contextual responses to customers' inquiries. The company will use the company's policies as the knowledge base. Which solution will meet these requirements MOST cost-effectively?",
        "options": [
            "A. Retrain the LLM on the company policy data.",
            "B. Fine-tune the LLM on the company policy data.",
            "C. Implement Retrieval Augmented Generation (RAG) for in-context responses.",
            "D. Use pre-training and data augmentation on the company policy data."
        ],
        "answer": "C. Implement Retrieval Augmented Generation (RAG) for in-context responses.",
        "explanation": "RAG retrieves relevant policy information and augments the LLM prompt in real-time, providing contextual responses without the high costs of retraining or fine-tuning the entire model. Retraining (A), fine-tuning (B), and pre-training (D) are more resource-intensive and less cost-effective for incorporating specific knowledge."
    },
    {
        "question": "A company is using Retrieval Augmented Generation (RAG) with Amazon Bedrock and Stable Diffusion to generate product images based on text descriptions. The results are often random and lack specific detail. The company wants to increase the specificity of the generated images. Which solution meets these requirements?",
        "options": [
            "A. Increase the number of generation steps.",
            "B. Use the MASK_IMAGE_BLACK mask source option.",
            "C. Increase the classifier-free guidance (CFG) scale.",
            "D. Increase the prompt strength."
        ],
        "answer": "C. Increase the classifier-free guidance (CFG) scale.",
        "explanation": "Increasing the CFG scale in Stable Diffusion emphasizes adherence to the text prompt over random noise, leading to more specific and detailed images. More generation steps (A) improve quality but not specificity, mask options (B) are for inpainting, and prompt strength (D) is related but CFG directly controls prompt fidelity."
    },
    {
        "question": "An ML research team develops custom ML models. The model artifacts are shared with other teams for integration into products and services. The ML team retains the model training code and data. The ML team wants to build a mechanism that the ML team can use to audit models. Which solution should the ML team use when publishing the custom ML models?",
        "options": [
            "A. Create documents with the relevant information. Store the documents in Amazon S3.",
            "B. Use AWS AI Service Cards for transparency and understanding models.",
            "C. Create Amazon SageMaker Model Cards with intended uses and training and inference details.",
            "D. Create model training scripts. Commit the model training scripts to a Git repository."
        ],
        "answer": "C. Create Amazon SageMaker Model Cards with intended uses and training and inference details.",
        "explanation": "Amazon SageMaker Model Cards provide a standardized way to document model details, including intended uses, training data, and performance metrics, facilitating audits and responsible AI practices. Storing docs in S3 (A) is generic, AWS AI Service Cards (B) don't exist in this context, and Git scripts (D) don't cover comprehensive auditing."
    },
    {
        "question": "A company is developing an ML model to make loan approvals. The company must implement a solution to detect bias in the model. The company must also be able to explain the model's predictions. Which solution will meet these requirements?",
        "options": [
            "A. Amazon SageMaker Clarify",
            "B. Amazon SageMaker Data Wrangler",
            "C. Amazon SageMaker Model Cards",
            "D. AWS AI Service Cards"
        ],
        "answer": "A. Amazon SageMaker Clarify",
        "explanation": "The correct answer is A. Amazon SageMaker Clarify, as it provides tools to detect bias in ML models and explain predictions, meeting the given requirements."
    },
    {
        "question": "An AI practitioner wants to predict the classification of flowers based on petal length, petal width, sepal length, and sepal width. Which algorithm meets these requirements?",
        "options": [
            "A. K-nearest neighbors (k-NN)",
            "B. K-mean",
            "C. Autoregressive Integrated Moving Average (ARIMA)",
            "D. Linear regression"
        ],
        "answer": "A. K-nearest neighbors (k-NN)",
        "explanation": "The correct answer is A. K-nearest neighbors (k-NN), which is suitable for classification tasks based on multiple features like petal length, petal width, sepal length, and sepal width. K-mean is a clustering algorithm, ARIMA is for time series forecasting, and linear regression is typically used for regression tasks."
    },
    {
        "question": "A company is introducing a mobile app that helps users learn foreign languages. The app makes text more coherent by calling a large language model (LLM). The company collected a diverse dataset of text and supplemented the dataset with examples of more readable versions. The company wants the LLM output to resemble the provided examples. Which metric should the company use to assess whether the LLM meets these requirements?",
        "options": [
            "A. Value of the loss function",
            "B. Semantic robustness",
            "C. Recall-Oriented Understudy for Gisting Evaluation (ROUGE) score",
            "D. Latency of the text generation"
        ],
        "answer": "C. Recall-Oriented Understudy for Gisting Evaluation (ROUGE) score",
        "explanation": "The correct answer is C. Recall-Oriented Understudy for Gisting Evaluation (ROUGE) score, which measures the similarity between machine-generated text and reference texts, making it ideal for assessing readability and coherence against provided examples. The other options are less relevant to this specific requirement."
    },
    {
        "question": "A company has developed a generative text summarization model by using Amazon Bedrock. The company will use Amazon Bedrock automatic model evaluation capabilities. Which metric should the company use to evaluate the accuracy of the model?",
        "options": [
            "A. Area Under the ROC Curve (AUC) score",
            "B. F1 score",
            "C. BERTScore",
            "D. Real world knowledge (RWK) score"
        ],
        "answer": "C. BERTScore",
        "explanation": "The correct answer is C. BERTScore, which is suitable for evaluating the semantic accuracy of text summarization models by comparing generated text with reference summaries. The other metrics are less appropriate for this task."
    },
    {
        "question": "A company notices that its foundation model (FM) generates images that are unrelated to the prompts. The company wants to modify the prompt techniques to decrease unrelated images. Which solution meets these requirements?",
        "options": [
            "A. Use zero-shot prompts.",
            "B. Use negative prompts.",
            "C. Use positive prompts.",
            "D. Use ambiguous prompts."
        ],
        "answer": "B. Use negative prompts.",
        "explanation": "The correct answer is B. Use negative prompts, which help guide the model to avoid generating unrelated content by specifying what should not be included. The other options are less effective for reducing unrelated images."
    },
    {
        "question": "A company is implementing intelligent agents to provide conversational search experiences for its customers. The company needs a database service that will support storage and queries of embeddings from a generative AI model as vectors in the database. Which AWS service will meet these requirements?",
        "options": [
            "A. Amazon Athena",
            "B. Amazon Aurora PostgreSQL",
            "C. Amazon Redshift",
            "D. Amazon EMR"
        ],
        "answer": "B. Amazon Aurora PostgreSQL",
        "explanation": "The correct answer is B. Amazon Aurora PostgreSQL, which supports vector storage and queries for embeddings, making it suitable for conversational search with generative AI. The other services are not optimized for this use case."
    },
    {
        "question": "A company is developing an ML model to predict customer churn. The model performs well on the training dataset but does not accurately predict churn for new data. Which solution will resolve this issue?",
        "options": [
            "A. Decrease the regularization parameter to increase model complexity.",
            "B. Increase the regularization parameter to decrease model complexity.",
            "C. Add more features to the input data.",
            "D. Train the model for more epochs."
        ],
        "answer": "B. Increase the regularization parameter to decrease model complexity.",
        "explanation": "The correct answer is B. Increase the regularization parameter to decrease model complexity, which helps prevent overfitting and improves generalization to new data. The other options may exacerbate the overfitting issue."
    },
    {
        "question": "A company wants to use a large language model (LLM) to generate concise, feature-specific descriptions for the company's products. Which prompt engineering technique meets these requirements?",
        "options": [
            "A. Create one prompt that covers all products. Edit the responses to make the responses more specific, concise, and tailored to each product.",
            "B. Create prompts for each product category that highlight the key features. Include the desired output format and length for each prompt response.",
            "C. Include a diverse range of product features in each prompt to generate creative and unique descriptions.",
            "D. Provide detailed, product-specific prompts to ensure precise and customized descriptions."
        ],
        "answer": "B. Create prompts for each product category that highlight the key features. Include the desired output format and length for each prompt response.",
        "explanation": "The correct answer is B. This technique ensures concise and feature-specific descriptions by structuring prompts with key features and desired output constraints, aligning with the requirements."
    },
    {
        "question": "A company wants to use large language models (LLMs) to produce code from natural language code comments. Which LLM feature meets these requirements?",
        "options": [
            "A. Text summarization",
            "B. Text generation",
            "C. Text completion",
            "D. Text classification"
        ],
        "answer": "B. Text generation",
        "explanation": "The correct answer is B. Text generation, which allows LLMs to create code based on natural language inputs like comments. The other features are not suited for this task."
    },
    {
        "question": "A company is using custom models in Amazon Bedrock for a generative AI application. The company wants to use a company managed encryption key to encrypt the model artifacts that the model customization jobs create. Which AWS service meets these requirements?",
        "options": [
            "A. AWS Key Management Service (AWS KMS)",
            "B. Amazon Inspector",
            "C. Amazon Macie",
            "D. AWS Secrets Manager"
        ],
        "answer": "A. AWS Key Management Service (AWS KMS)",
        "explanation": "The correct answer is A. AWS Key Management Service (AWS KMS), which enables the use of company-managed encryption keys for securing model artifacts. The other services do not provide this capability."
    },
    {
        "question": "Which phase of the ML lifecycle determines compliance and regulatory requirements?",
        "options": [
            "A. Feature engineering",
            "B. Model training",
            "C. Data collection",
            "D. Business goal identification"
        ],
        "answer": "D. Business goal identification",
        "explanation": "The correct answer is D. Business goal identification. This phase involves defining the objectives and requirements of the ML project, including compliance and regulatory considerations, which are critical to ensure the solution aligns with legal and ethical standards."
    },
    {
        "question": "Which factor relates to the explainability of the AI solution's decisions?",
        "options": [
            "A. Model complexity",
            "B. Training time",
            "C. Number of hyperparameters",
            "D. Deployment time"
        ],
        "answer": "A. Model complexity",
        "explanation": "The correct answer is A. Model complexity. The complexity of a model can impact its explainability, as simpler models are generally easier to interpret and explain, which is crucial for security and audit purposes in AI solutions."
    },
    {
        "question": "Which solution meets these requirements?",
        "options": [
            "A. Deploy the model on an Amazon EC2 instance.",
            "B. Deploy the model on an Amazon Elastic Kubernetes Service (Amazon EKS) cluster.",
            "C. Deploy the model by using Amazon CloudFront with an Amazon S3 integration.",
            "D. Deploy the model by using an Amazon SageMaker endpoint."
        ],
        "answer": "D. Deploy the model by using an Amazon SageMaker endpoint.",
        "explanation": "The correct answer is D. Deploy the model by using an Amazon SageMaker endpoint. SageMaker provides a managed service to deploy ML models without managing servers or infrastructure, meeting the company's requirements for real estate price predictions."
    },
    {
        "question": "Which solution meets these requirements?",
        "options": [
            "A. Use Amazon SageMaker and iterate with newer data",
            "B. Use Amazon Personalize and iterate with historical data.",
            "C. Use Amazon CloudWatch to analyze customer orders.",
            "D. Use Amazon Rekognition to optimize the model."
        ],
        "answer": "A. Use Amazon SageMaker and iterate with newer data",
        "explanation": "The correct answer is A. Use Amazon SageMaker and iterate with newer data. SageMaker allows for continuous model improvement with new data, which aligns with the food service company's need to decrease food waste and increase sales revenue."
    },
    {
        "question": "Which solution meets these requirements?",
        "options": [
            "A. Create a time-series forecasting model to analyze the medication reviews by using Amazon Personalize.",
            "B. Create medication review summaries by using Amazon Bedrock large language models (LLMs).",
            "C. Create a classification model that categorizes medications into different groups by using Amazon SageMaker.",
            "D. Create medication review summaries by using Amazon Rekognition."
        ],
        "answer": "B. Create medication review summaries by using Amazon Bedrock large language models (LLMs).",
        "explanation": "The correct answer is B. Create medication review summaries by using Amazon Bedrock large language models (LLMs). Bedrock LLMs are suitable for analyzing and summarizing text data like user reviews, providing a concise overview for each medication."
    },
    {
        "question": "Select and order the correct steps from the following list to develop a well-architected ML workload. Each step should be selected one time.",
        "options": [
            "Select...",
            "Deploy model",
            "Develop model",
            "Monitor model",
            "Define business goal and frame ML problem"
        ],
        "answer": "Step 1: Define business goal and frame ML problem, Step 2: Select..., Step 3: Develop model, Step 4: Deploy model, Step 5: Monitor model",
        "explanation": "The correct order is: Define business goal and frame ML problem (Step 1), Select... (Step 2, implying model selection), Develop model (Step 3), Deploy model (Step 4), and Monitor model (Step 5). This sequence ensures a structured approach to building a well-architected ML workload."
    },
    {
        "question": "Which strategy will determine if a foundation model (FM) effectively meets business objectives?",
        "options": [
            "A. Evaluate the model's performance on benchmark datasets.",
            "B. Analyze the model's architecture and hyperparameters.",
            "C. Assess the model's alignment with specific use cases.",
            "D. Measure the computational resources required for model deployment."
        ],
        "answer": "C. Assess the model's alignment with specific use cases.",
        "explanation": "The correct answer is C. Assess the model's alignment with specific use cases. This strategy ensures the foundation model meets the specific business objectives by evaluating its relevance and effectiveness for intended applications."
    },
    {
        "question": "Which ML model type meets these requirements?",
        "options": [
            "A. Logistic regression model",
            "B. Deep learning model built on principal components",
            "C. K-nearest neighbors (k-NN) model",
            "D. Neural network"
        ],
        "answer": "A. Logistic regression model",
        "explanation": "The correct answer is A. Logistic regression model. This model type allows employees to view and adjust weights based on domain knowledge and expertise, which is ideal for a lead prioritization application."
    },
    {
        "question": "Which type of learning should the company use to train the model?",
        "options": [
            "A. Supervised learning",
            "B. Unsupervised learning",
            "C. Reinforcement learning",
            "D. Active learning"
        ],
        "answer": "A. Supervised learning",
        "explanation": "The correct answer is A. Supervised learning. With a large dataset of labeled images and no intent to label more data, supervised learning is the appropriate approach to train the model for classifying different types of animals."
    },
    {
        "question": "Which technique can a company use to lower bias and toxicity in generative AI applications during the post-processing ML lifecycle?",
        "options": [
            "A. Human-in-the-loop",
            "B. Data augmentation",
            "C. Feature engineering",
            "D. Adversarial training"
        ],
        "answer": "A. Human-in-the-loop",
        "explanation": "Human-in-the-loop is a post-processing technique where human reviewers evaluate and filter AI outputs to reduce bias and toxicity. The other options (data augmentation, feature engineering, and adversarial training) are typically applied during earlier stages like data preparation or model training. This answer is correct based on standard ML lifecycle practices for generative AI."
    },
    {
        "question": "A company wants to create an ML model to predict customer satisfaction. The company needs fully automated model tuning. Which AWS service meets these requirements?",
        "options": [
            "A. Amazon Personalize",
            "B. Amazon SageMaker",
            "C. Amazon Athena",
            "D. Amazon Comprehend"
        ],
        "answer": "B. Amazon SageMaker",
        "explanation": "Amazon SageMaker provides fully automated model tuning through features like SageMaker Autopilot, which handles hyperparameter optimization without manual intervention. Amazon Personalize is for recommendation systems, Athena is for querying data, and Comprehend is for NLP tasks. This answer is correct as per AWS documentation on SageMaker capabilities."
    },
    {
        "question": "An e-commerce company wants to improve search engine recommendations by customizing the results for each user of the company's e-commerce platform. Which AWS service meets these requirements?",
        "options": [
            "A. Amazon Personalize",
            "B. Amazon Kendra",
            "C. Amazon Rekognition",
            "D. Amazon Transcribe"
        ],
        "answer": "A. Amazon Personalize",
        "explanation": "Amazon Personalize enables personalized recommendations and search results tailored to individual users. Amazon Kendra is for enterprise search, Rekognition for image analysis, and Transcribe for speech-to-text. This answer is correct for user-specific customization in e-commerce."
    },
    {
        "question": "A company needs to log all requests made to its Amazon Bedrock API. The company must retain the logs securely for 5 years at the lowest possible cost. Which combination of AWS service and storage class meets these requirements? (Choose two.)",
        "options": [
            "A. AWS CloudTrail",
            "B. Amazon CloudWatch",
            "C. AWS Audit Manager",
            "D. Amazon S3 Intelligent-Tiering",
            "E. Amazon S3 Standard"
        ],
        "answer": "A. AWS CloudTrail, D. Amazon S3 Intelligent-Tiering",
        "explanation": "AWS CloudTrail logs API requests, and Amazon S3 Intelligent-Tiering optimizes storage costs for long-term retention by automatically moving data to cheaper access tiers. The other options do not provide the optimal combination for logging and cost-effective long-term storage. This multi-select answer is correct for secure, low-cost log retention."
    },
    {
        "question": "A manufacturing company uses AI to inspect products and find any damages or defects. Which type of AI application is the company using?",
        "options": [
            "A. Recommendation system",
            "B. Natural language processing (NLP)",
            "C. Computer vision",
            "D. Image processing"
        ],
        "answer": "C. Computer vision",
        "explanation": "Computer vision is the AI discipline focused on enabling machines to interpret and understand visual information, such as detecting defects in products. Recommendation systems are for suggestions, NLP for text, and image processing is a broader non-AI technique. This answer is correct for visual inspection tasks."
    },
    {
        "question": "A bank has fine-tuned a large language model (LLM) to expedite the loan approval process. During an external audit of the model, the company discovered that the model was approving loans at a faster pace for a specific demographic than for other demographics. How should the bank fix this issue MOST cost-effectively?",
        "options": [
            "A. Include more diverse training data. Fine-tune the model again by using the new data.",
            "B. Use Retrieval Augmented Generation (RAG) with the fine-tuned model.",
            "C. Use AWS Trusted Advisor checks to eliminate bias.",
            "D. Pre-train a new LLM with more diverse training data."
        ],
        "answer": "A. Include more diverse training data. Fine-tune the model again by using the new data.",
        "explanation": "Fine-tuning with more diverse data is the most cost-effective way to address bias in an already fine-tuned model, as pre-training a new LLM from scratch is resource-intensive. RAG helps with factual accuracy but not inherent bias, and Trusted Advisor focuses on infrastructure, not model bias. This answer is correct for cost-effective bias mitigation."
    },
    {
        "question": "A company wants to develop an AI application to help its employees check open customer claims, identify details for a specific claim, and access documents for a claim. Which solution meets these requirements?",
        "options": [
            "A. Use Agents for Amazon Bedrock with Amazon Fraud Detector to build the application.",
            "B. Use Agents for Amazon Bedrock with Amazon Bedrock Knowledge Bases to build the application.",
            "C. Use Amazon Personalize with Amazon Bedrock knowledge bases to build the application.",
            "D. Use Amazon SageMaker to build the application by training a new ML model."
        ],
        "answer": "B. Use Agents for Amazon Bedrock with Amazon Bedrock Knowledge Bases to build the application.",
        "explanation": "Agents for Amazon Bedrock combined with Knowledge Bases enable retrieval and processing of claim details and documents using generative AI. Fraud Detector is for fraud, Personalize for recommendations, and SageMaker would require custom training. This answer is correct for document access and claim handling."
    },
    {
        "question": "A company needs to monitor the performance of its ML systems by using a highly scalable AWS service. Which AWS service meets these requirements?",
        "options": [
            "A. Amazon CloudWatch",
            "B. AWS CloudTrail",
            "C. AWS Trusted Advisor",
            "D. AWS Config"
        ],
        "answer": "A. Amazon CloudWatch",
        "explanation": "Amazon CloudWatch provides scalable monitoring for metrics, logs, and performance of ML systems. CloudTrail is for auditing, Trusted Advisor for optimizations, and Config for configuration changes. This answer is correct for performance monitoring."
    },
    {
        "question": "A company has developed a large language model (LLM) and wants to make the LLM available to multiple internal teams. The company needs to select the appropriate inference mode from the following list for each use case. Each inference mode should be selected once or more times.",
        "options": [
            "Batch transform",
            "Real-time inference"
        ],
        "answer": "The company's chatbot needs predictions from the LLM to understand user intent with minimal latency: Real-time inference; A data processing job needs to query the LLM to process gigabytes of text files on weekends: Batch transform; The company's engineering team needs to create an API that can process small pieces of text content and provide low-latency predictions: Real-time inference",
        "explanation": "Real-time inference is suitable for low-latency, interactive use cases like chatbots and APIs, while batch transform is for processing large volumes of data offline, such as weekend jobs. This matching is correct based on AWS inference modes for LLMs."
    },
    {
        "question": "A hospital is developing an AI system to assist doctors in diagnosing diseases based on patient records and medical images. To comply with regulations, the sensitive patient data must not leave the country the data is located in. Which data governance strategy will ensure compliance and protect patient privacy?",
        "options": [
            "A. Data residency",
            "B. Data quality",
            "C. Data discoverability",
            "D. Data enrichment"
        ],
        "answer": "A. Data residency",
        "explanation": "Data residency ensures data remains within specific geographic boundaries to comply with regulations like data sovereignty laws. The other options address quality, findability, or enhancement but not location restrictions. This answer is correct for privacy and compliance in sensitive data handling."
    },
    {
        "question": "Which AWS service makes foundation models (FMs) available to help users build and scale generative AI applications?",
        "options": [
            "A. Amazon Q Developer",
            "B. Amazon Bedrock",
            "C. Amazon Kendra",
            "D. Amazon Comprehend"
        ],
        "answer": "B. Amazon Bedrock",
        "explanation": "Amazon Bedrock is the AWS service that provides access to foundation models from various providers, enabling users to build and scale generative AI applications. The provided answer is correct."
    },
    {
        "question": "A company wants to enhance response quality for a large language model (LLM) for complex problem-solving tasks. The tasks require detailed reasoning and a step-by-step explanation process. Which prompt engineering technique meets these requirements?",
        "options": [
            "A. Few-shot prompting",
            "B. Zero-shot prompting",
            "C. Directional stimulus prompting",
            "D. Chain-of-thought prompting"
        ],
        "answer": "D. Chain-of-thought prompting",
        "explanation": "Chain-of-thought prompting encourages the model to break down complex problems into step-by-step reasoning, improving response quality for tasks requiring detailed explanations. The provided answer is correct."
    },
    {
        "question": "An AI practitioner is developing a prompt for an Amazon Titan model. The model is hosted on Amazon Bedrock. The AI practitioner is using the model to solve numerical reasoning challenges. The AI practitioner adds the following phrase to the end of the prompt: 'Ask the model to show its work by explaining its reasoning step by step.' Which prompt engineering technique is the AI practitioner using?",
        "options": [
            "A. Chain-of-thought prompting",
            "B. Prompt injection",
            "C. Few-shot prompting",
            "D. Prompt templating"
        ],
        "answer": "A. Chain-of-thought prompting",
        "explanation": "Adding a phrase to encourage step-by-step reasoning is a classic example of chain-of-thought prompting, which helps in solving numerical or logical challenges. The provided answer is correct."
    },
    {
        "question": "A company is building a mobile app for users who have a visual impairment. The app must be able to hear what users say and provide voice responses. Which solution will meet these requirements?",
        "options": [
            "A. Use a deep learning neural network to perform speech recognition.",
            "B. Build ML models to search for patterns in numeric data.",
            "C. Use generative AI summarization to generate human-like text.",
            "D. Build custom models for image classification and recognition."
        ],
        "answer": "A. Use a deep learning neural network to perform speech recognition.",
        "explanation": "The requirements involve speech-to-text (hearing users) and text-to-speech (voice responses), which are achieved through deep learning neural networks for speech recognition. The provided answer is correct."
    },
    {
        "question": "Which option is a characteristic of AI governance frameworks for building trust and deploying human-centered AI technologies?",
        "options": [
            "A. Expanding initiatives across business units to create long-term business value",
            "B. Ensuring alignment with business standards, revenue goals, and stakeholder expectations",
            "C. Overcoming challenges to drive business transformation and growth",
            "D. Developing policies and guidelines for data, transparency, responsible AI, and compliance"
        ],
        "answer": "D. Developing policies and guidelines for data, transparency, responsible AI, and compliance",
        "explanation": "AI governance frameworks focus on policies for data management, transparency, responsibility, and compliance to build trust in human-centered AI. The provided answer is correct."
    },
    {
        "question": "A company wants to find groups for its customers based on the customers' demographics and buying patterns. Which algorithm should the company use to meet this requirement?",
        "options": [
            "A. K-nearest neighbors (k-NN)",
            "B. K-means",
            "C. Decision tree",
            "D. Support vector machine"
        ],
        "answer": "B. K-means",
        "explanation": "K-means is a clustering algorithm suitable for grouping customers based on demographics and patterns without predefined labels. The provided answer is correct."
    },
    {
        "question": "A company's large language model (LLM) is experiencing hallucinations. How can the company decrease hallucinations?",
        "options": [
            "A. Set up Agents for Amazon Bedrock to supervise the model training.",
            "B. Use data pre-processing and remove any data that causes hallucinations.",
            "C. Decrease the temperature inference parameter for the model.",
            "D. Use a foundation model (FM) that is trained to not hallucinate."
        ],
        "answer": "C. Decrease the temperature inference parameter for the model.",
        "explanation": "Lowering the temperature parameter makes the model's output more deterministic and less prone to hallucinations. The provided answer is correct."
    },
    {
        "question": "A company wants to keep its foundation model (FM) relevant by using the most recent data. The company wants to implement a model training strategy that includes regular updates to the FM. Which solution meets these requirements?",
        "options": [
            "A. Batch learning",
            "B. Continuous pre-training",
            "C. Static training",
            "D. Latent training"
        ],
        "answer": "B. Continuous pre-training",
        "explanation": "Continuous pre-training allows for ongoing updates with recent data to keep the foundation model relevant. The provided answer is correct."
    },
    {
        "question": "An e-commerce company is using a generative AI chatbot to respond to customer inquiries. The company wants to measure the financial effect of the chatbot on the company's operations. Which metric should the company use?",
        "options": [
            "A. Number of customer inquiries handled",
            "B. Cost of training AI models",
            "C. Cost for each customer conversation",
            "D. Average handled time (AHT)"
        ],
        "answer": "C. Cost for each customer conversation",
        "explanation": "Cost per conversation directly measures the financial impact by evaluating efficiency and operational costs of the chatbot. The provided answer is correct."
    },
    {
        "question": "A company wants to develop ML applications to improve business operations and efficiency. Select the correct ML paradigm from the following list for each use case. Each ML paradigm should be selected one or more times.",
        "options": [
            "Binary classification: Supervised learning or Unsupervised learning",
            "Multi-class classification: Supervised learning or Unsupervised learning",
            "K-means clustering: Supervised learning or Unsupervised learning",
            "Dimensionality reduction: Supervised learning or Unsupervised learning"
        ],
        "answer": "Binary classification: Supervised learning, Multi-class classification: Supervised learning, K-means clustering: Unsupervised learning, Dimensionality reduction: Unsupervised learning",
        "explanation": "Binary and multi-class classification require labeled data (supervised), while K-means clustering and dimensionality reduction do not (unsupervised). The provided answers are correct."
    },
    {
        "question": "Which solution gives the LLM the ability to use content from previous customer messages?",
        "options": [
            "A. Turn on model invocation logging to collect messages",
            "B. Add messages to the model prompt",
            "C. Use Amazon Personalize to save conversation history",
            "D. Use Provisioned Throughput for the LLM"
        ],
        "answer": "B. Add messages to the model prompt",
        "explanation": "The correct answer is B. Adding messages to the model prompt allows the LLM to use content from previous customer messages by including them in the context for each interaction. The other options do not directly enable the LLM to utilize previous messages effectively: A is for logging, C is for personalization rather than conversation history, and D is related to throughput and not message context."
    },
    {
        "question": "Which AWS service meets these requirements?",
        "options": [
            "A. Amazon Macie",
            "B. Amazon Transcribe",
            "C. Amazon Bedrock",
            "D. Amazon Textract"
        ],
        "answer": "C. Amazon Bedrock",
        "explanation": "The correct answer is C. Amazon Bedrock is suitable for using foundation models (FMs) to automate recommendations based on customer location. The other options are not designed for this purpose: A (Amazon Macie) is for data security, B (Amazon Transcribe) is for speech-to-text, and D (Amazon Textract) is for document text extraction."
    },
    {
        "question": "What does an F1 score measure in the context of foundation model (FM) performance?",
        "options": [
            "A. Model precision and recall",
            "B. Model speed in generating responses",
            "C. Financial cost of operating the model",
            "D. Energy efficiency of the model's computations"
        ],
        "answer": "A. Model precision and recall",
        "explanation": "The correct answer is A. The F1 score is a metric that balances precision and recall, commonly used to evaluate the performance of foundation models. The other options (B, C, D) are not related to the F1 score."
    },
    {
        "question": "Which strategy will meet these requirements MOST cost-effectively?",
        "options": [
            "A. Fine-tune the model regularly",
            "B. Train the model by using context data",
            "C. Pre-train and benchmark the model by using context data",
            "D. Use Retrieval Augmented Generation (RAG) with prompt engineering techniques"
        ],
        "answer": "D. Use Retrieval Augmented Generation (RAG) with prompt engineering techniques",
        "explanation": "The correct answer is D. Retrieval Augmented Generation (RAG) with prompt engineering is a cost-effective strategy as it leverages existing data and models without requiring extensive retraining or pre-training. Options A, B, and C involve more resource-intensive processes like regular fine-tuning or pre-training."
    },
    {
        "question": "Which AWS services will help the company assess compliance requirements? (Choose two.)",
        "options": [
            "A. AWS Audit Manager",
            "B. AWS Config",
            "C. Amazon Inspector",
            "D. Amazon CloudWatch",
            "E. AWS CloudTrail"
        ],
        "answer": ["A. AWS Audit Manager", "B. AWS Config"],
        "explanation": "The correct answers are A and B. AWS Audit Manager helps automate compliance assessments, and AWS Config provides configuration tracking and compliance auditing. The other options (C, D, E) are not primarily designed for compliance assessment: C (Amazon Inspector) is for security, D (Amazon CloudWatch) is for monitoring, and E (AWS CloudTrail) is for activity logging."
    },
    {
        "question": "Which core dimension of responsible AI does this scenario present?",
        "options": [
            "A. Fairness",
            "B. Explainability",
            "C. Privacy and security",
            "D. Transparency"
        ],
        "answer": "A. Fairness",
        "explanation": "The correct answer is A. The scenario involves a dataset not representative of all demographics, which relates to the fairness dimension of responsible AI. The other options (B, C, D) are not directly applicable here."
    },
    {
        "question": "Which option is a benefit of using Amazon SageMaker Model Cards to document AI models?",
        "options": [
            "A. Providing a visually appealing summary of a model's capabilities",
            "B. Standardizing information about a model's purpose, performance, and limitations",
            "C. Reducing the overall computational requirements of a model",
            "D. Physically storing models for archival purposes"
        ],
        "answer": "B. Standardizing information about a model's purpose, performance, and limitations",
        "explanation": "The correct answer is B. Amazon SageMaker Model Cards are designed to standardize documentation of a model's purpose, performance, and limitations. The other options (A, C, D) are not primary benefits of Model Cards."
    },
    {
        "question": "Select the correct Amazon Bedrock policy from the following list for each mitigation action. Each filter policy should be selected one time.",
        "options": [
            "A. Classify the following text as sports, politics, or entertainment [input text]",
            "B. Classify the following image as [target class]. Classify the following image as [target class]"
        ],
        "answer": "B. Classify the following image as [target class]. Classify the following image as [target class]",
        "explanation": "The correct answer is B. The context suggests a need for image classification, which aligns with the policy to classify images as a target class. Option A is for text classification and does not match the image-related mitigation action."
    },
    {
        "question": "A company is using a generative AI model to develop a digital assistant. The model's responses occasionally include undesirable and potentially harmful content. Select the correct Amazon Bedrock policy from the following list for each mitigation action. Each filter policy should be selected one time.",
        "options": [
            "A. Block prompt or model responses that contain harmful content such as hate, insults, violence, or misconduct",
            "B. Avoid subjects related to illegal investment advice or legal advice"
        ],
        "answer": "A. Block prompt or model responses that contain harmful content such as hate, insults, violence, or misconduct",
        "explanation": "The correct answer is A. This policy addresses the need to block harmful content, which matches the scenario of undesirable and potentially harmful responses. Option B is more specific to investment or legal advice and less relevant here."
    },
    {
        "question": "Which solution fully automates the sensitive information detection process with the LEAST development effort?",
        "options": [
            "A. Configure Amazon Macie to detect sensitive information in the documents that are uploaded to Amazon S3",
            "B. Use Amazon SageMaker endpoints to deploy a large language model (LLM) to redact sensitive data",
            "C. Develop multiple regex patterns to detect sensitive data. Expose the regex patterns on an Amazon SageMaker notebook",
            "D. Ask the customers to avoid sharing sensitive information in their email messages"
        ],
        "answer": "A. Configure Amazon Macie to detect sensitive information in the documents that are uploaded to Amazon S3",
        "explanation": "The correct answer is A. Amazon Macie provides an automated solution for detecting sensitive information with minimal development effort. Options B and C require more development (deploying an LLM or creating regex patterns), and D relies on user action rather than automation."
    },
    {
        "question": "Which solution meets these requirements MOST cost-effectively?",
        "options": [
            "A. Fine-tune the FM.",
            "B. Retrain the FM.",
            "C. Train a new FM.",
            "D. Use prompt engineering."
        ],
        "answer": "D. Use prompt engineering.",
        "explanation": "The suggested answer, D. Use prompt engineering, is correct. Prompt engineering is a cost-effective method to improve the accuracy of responses from a generative AI application using a foundation model (FM) on Amazon Bedrock, as it involves optimizing the input prompts without requiring extensive retraining or fine-tuning of the model. Fine-tuning (A) and retraining (B) the FM, or training a new FM (C), are more resource-intensive and expensive processes compared to prompt engineering."
    }
]